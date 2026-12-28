"""US8958161B2/example-1: zoom lens, 16 elements, 53.6 to 105.6 mm, f/2.34 to 2.81. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d14, d16, d26
    1: (53.6, 2.34, 13.75, 20.35, 28.13, 2.77, 17.63, 8.83),
    2: (75.31, 2.6, 9.85, 33.32, 15.01, 2.83, 8.78, 17.77),
    3: (105.6, 2.81, 7.05, 44.08, 3.65, 1.26, 1.59, 27.13),
}


def rows(d5, d10, d14, d16, d26):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (123.308, 9.85, (1.487, 70.2)),  # 1
        (-106.082, 3.16, (1.72, 46)),
        (-188.372, 0.22, None),
        (65.115, 4.05, (1.516, 64.1)),
        (90.459, d5, None),  # 5
        (238.217, 1.65, (1.603, 60.6)),
        (26.675, 7.52, None),
        (-60.008, 1.4, (1.516, 64.1)),
        (30.708, 3.4, (1.799, 42.2)),
        (207.738, d10, None),  # 10
        (0.0, 3.83, None),  # 11: stop
        (-25.981, 1.83, (1.698, 30.1)),
        (56.193, 7.1, (1.696, 55.5)),
        (-46.339, d14, None),
        (-479.991, 4.05, (1.808, 22.7)),  # 15
        (-53.463, d16, None),
        (33.545, 4.75, (1.808, 22.7)),
        (63.732, 4.19, None),
        (-119.184, 2.53, (1.516, 64.1)),
        (-82.12, 3.54, None),  # 20
        (92.619, 1.72, (1.805, 25.4)),
        (20.404, 13.75, (1.603, 60.6)),
        (-116.593, 2.03, None),
        (-38.474, 1.95, (1.806, 33.3)),
        (38.482, 7.35, (1.516, 64.1)),  # 25
        (-56.368, d26, None),
        (88.275, 5.05, (1.805, 25.4)),
        (-167.93, 3.94, None),
        (0.0, 1.5, None),
        (0.0, 28.0, (1.516, 64.1)),  # 30
        (0.0, 7.82, (1.516, 64.1)),
        (0.0, 2.04, None),
        (0.0, 19.5, (1.805, 25.4)),
        (0.0, 3.1, None),
        (0.0, 1.32, (1.516, 64.1)),  # 35
        (0.0, 2.08, None),
        (0.0, 0.7, (1.516, 64.1)),
        (0.0, 1.24, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
