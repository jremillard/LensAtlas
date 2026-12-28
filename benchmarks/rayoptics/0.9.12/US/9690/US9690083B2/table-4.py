"""US9690083B2/table-4: zoom lens, 14 elements, 15.45 to 43.85 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d16, d27
    1: (15.45, 2.9, 17.6, 2.6, 7.23, 6.38, 7.507815),
    2: (26.0, 2.9, 10.2, 8.84, 5.69, 1.68, 7.512066),
    3: (43.85, 2.9, 5.9, 13.04, 1.6, 1.58, 7.498146),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.71, 1.2, (1.8081, 22.8)),  # 1
        (22.977, 7.0, (1.497, 81.6)),
        (642.613, 3.78, None),
        (24.052, 3.9, (1.497, 81.6)),
        (343.63, d5, None),  # 5
        (0.0, 0.9, (1.816, 46.6)),
        (16.669, 0.65, None),
        (-76.672, 1.0, (1.7725, 49.6)),
        (8.141, 2.45, (1.84666, 23.8)),
        (151.581, 0.75, None),  # 10
        (-17.229, 0.9, (1.816, 46.6)),
        (64.233, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (79.73, 2.5, (1.63854, 55.4)),
        (-10.326, 0.9, (1.91082, 35.2)),  # 15
        (-20.877, d16, None),
        (12.14, 3.0, (1.618, 63.4)),
        (39.593, 1.15, None),
        (9.082, 3.5, (1.497, 81.6)),
        (90.187, 1.0, (1.801, 35)),  # 20
        (7.652, 0.55, None),
        (13.401, 2.8, (1.83481, 42.7)),
        (-21.3, 0.85, None),
        (-9.404, 1.85, (1.74077, 27.8)),
        (-21.16, 5.0, None),  # 25
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d27, None),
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
