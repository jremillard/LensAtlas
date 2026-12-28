"""US11860348B2/example-1: zoom lens, 22 elements, 206 to 485.01 mm, f/4.09 to 4.1. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d6, d10, d14, d32, d36
    1: (206.0, 4.09, 6.0, 10.7, 24.66, 77.95, 1.27, 62.96),
    2: (316.02, 4.1, 3.92, 62.95, 11.58, 38.78, 3.3, 60.94),
    3: (485.01, 4.1, 2.55, 110.6, 1.71, 1.0, 1.0, 63.24),
}


def rows(d6, d10, d14, d32, d36):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (248.192, 10.81, (1.497, 81.5)),  # 1
        (-1007.866, 93.92, None),
        (222.406, 10.34, (1.43387, 95.1)),
        (-252.824, 0.2, None),
        (-251.973, 2.4, (1.6134, 44.3)),  # 5
        (420.422, d6, None),
        (321.884, 2.4, (1.59175, 43.6)),
        (82.316, 7.02, None),
        (-135.931, 2.0, (1.497, 81.5)),
        (529.745, d10, None),  # 10
        (126.315, 4.22, (1.80518, 25.4)),
        (3742.503, 1.97, None),
        (-203.607, 2.0, (1.497, 81.5)),
        (221.186, d14, None),
        (80.565, 7.57, (1.43875, 94.7)),  # 15
        (-400.051, 0.2, None),
        (81.828, 4.73, (1.43875, 94.7)),
        (287.027, 25.54, None),
        (0.0, 5.18, None),  # 19: stop
        (64.019, 3.48, (1.497, 81.5)),  # 20
        (134.232, 3.04, None),
        (-119.502, 2.0, (1.72916, 54.7)),
        (47.661, 3.68, None),
        (116.667, 1.8, (1.72047, 34.7)),
        (60.414, 6.63, (1.497, 81.5)),  # 25
        (-95.36, 0.15, None),
        (87.909, 3.18, (1.91082, 35.3)),
        (775.767, 3.27, None),
        (-108.619, 1.8, (1.91082, 35.3)),
        (5245.315, 0.93, None),  # 30
        (69.836, 7.58, (1.48749, 70.2)),
        (-64.861, d32, None),
        (66.524, 1.8, (1.92286, 20.9)),
        (44.442, 11.14, None),
        (-125.659, 1.3, (1.59282, 68.6)),  # 35
        (89.736, d36, None),
        (121.24, 6.76, (1.6134, 44.3)),
        (-97.863, 0.15, None),
        (82.871, 5.36, (1.69925, 30.3)),
        (-360.199, 2.06, None),  # 40
        (28868.349, 2.0, (1.53775, 74.7)),
        (84.29, 4.87, None),
        (-89.575, 2.0, (1.76385, 48.5)),
        (180.746, 53.96, None),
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
