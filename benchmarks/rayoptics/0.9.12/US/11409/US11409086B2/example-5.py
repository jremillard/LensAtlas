"""US11409086B2/example-5: zoom lens, 16 elements, 51.41 to 242.92 mm, f/4.64 to 6.17. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d22, d25, d29
    1: (51.41, 4.64, 16.1, 11.8, 39.007, 6.543, 30.077, 16.655),
    2: (86.25, 5.14, None, 35.13, 24.446, 9.225, 23.599, 25.663),
    3: (242.92, 6.17, None, 72.602, 3.0, 3.0, 25.088, 43.155),
}


def rows(d5, d10, d22, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (89.5111, 3.9, (1.5168, 64.1)),  # 1
        (-6223.1448, 0.1, None),
        (121.4213, 2.3, (1.60342, 38)),
        (42.3807, 6.292, (1.48749, 70.3)),
        (500.0001, d5, None),  # 5
        (6605.0198, 0.98, (1.7725, 49.6)),
        (45.1006, 2.29, None),
        (-41.1183, 1.2, (1.7859, 44.2)),
        (62.1066, 2.079, (1.94595, 18)),
        (-284.9, d10, None),  # 10
        (90.4966, 4.093, (1.497, 81.6)),
        (-25.5774, 1.3, (1.85026, 32.4)),
        (-63.8809, 0.1, None),
        (33.0967, 2.552, (1.5168, 64.1)),
        (190.9028, 2.0, None),  # 15
        (0.0, 13.262, None),  # 16: stop
        (81.0, 1.3, (1.71736, 29.6)),
        (28.8513, 1.055, None),
        (90.0, 2.05, (1.71999, 50.3)),
        (-84.724, 0.1, None),  # 20
        (30.6025, 2.0, (1.71999, 50.3)),
        (101.0101, d22, None),
        (40.743, 2.8, (1.79504, 28.7)),
        (-34.7191, 1.3, (1.8044, 39.6)),
        (22.0813, d25, None),  # 25
        (-38.895, 3.054, (1.61272, 58.5)),
        (-21.0897, 0.1, None),
        (-25.0054, 1.25, (1.91082, 35.2)),
        (-52.2528, d29, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
