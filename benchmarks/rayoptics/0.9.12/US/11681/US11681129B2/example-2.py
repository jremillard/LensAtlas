"""US11681129B2/example-2: zoom lens, 8 elements, 3.4 to 8.5 mm, f/2.27 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15
    1: (3.4, 2.27, 43.62, 11.23, 5.76),
    2: (5.95, 2.86, 28.58, 4.06, 8.98),
    3: (8.5, 3.5, 20.87, 1.2, 12.2),
}


def rows(d6, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (49.926, 0.6, (1.90366, 31.3)),  # 1
        (5.286, 2.65, None),
        (-16.5, 0.4, (1.72916, 54.7)),
        (16.398, 0.37, None),
        (12.284, 1.67, (1.92286, 18.9)),  # 5
        (-126.006, d6, None),
        (0.0, 0.1, None),  # 7: stop
        (11.018, 0.3, (1.84666, 23.8)),
        (5.5, 2.17, (1.497, 81.5)),
        (-19.883, 0.1, None),  # 10
        (5.65, 3.93, (1.84666, 23.8)),
        (4.302, 0.88, None),
        (7.8, 3.13, (1.59522, 67.7)),
        (-3.63, 0.5, (1.90366, 31.3)),
        (-7.222, d15, None),  # 15
        (0.0, 0.8, (1.52, 61.4)),
        (0.0, 0.37, None),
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
