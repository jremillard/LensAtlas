"""US9778445B2/example-3: zoom lens, 25 elements, 13.16 to 476.753 mm, f/2.45 to 7.13. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25

POSITIONS = {  # focal length, F-number, d8, d17, d25, d28
    1: (13.16, 2.45, 3.587, 84.552, 3.0, 47.758),
    2: (65.756, 4.08, 51.335, 36.804, 21.715, 29.043),
    3: (476.753, 7.13, 85.677, 2.462, 48.091, 2.667),
}


def rows(d8, d17, d25, d28):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (90.87887, 2.418, (1.50001, 73.91)),  # 1
        (52.93674, 15.832, (1.497, 81.54)),
        (1078.00597, 0.954, None),
        (79.44116, 2.014, (1.83714, 39.36)),
        (48.49353, 11.785, (1.497, 81.54)),  # 5
        (6074.67193, 0.758, None),
        (-5801.1316, 2.0, (1.497, 81.54)),
        (242.11765, d8, None),
        (-171.05762, 1.691, (1.73004, 55)),
        (62.64558, 2.341, None),  # 10
        (-94.51213, 1.0, (1.71299, 53.87)),
        (72.01444, 1.0, None),
        (27.44271, 5.039, (1.95001, 18.37)),
        (64.88904, 1.241, (1.79019, 41.51)),
        (25.99552, 3.998, None),  # 15
        (-86.19512, 0.8, (1.70936, 55.6)),
        (81.96521, d17, None),
        (167.01058, 2.982, (1.80001, 48)),
        (-52.94757, 0.1, None),
        (-52.94757, 0.823, (1.79719, 41.34)),  # 20
        (-72.93886, 8.838, None),
        (61.83946, 2.01, (1.7177, 55.62)),
        (-32.38593, 1.356, (1.89498, 23.97)),
        (-102.93667, 3.0, None),
        (0.0, d25, None),  # 25: stop
        (-50.18296, 0.81, (1.87658, 40.15)),
        (15.0908, 1.655, (2.00001, 25.62)),
        (40.29609, d28, None),
        (23.63938, 5.38, (1.497, 81.54)),
        (-110.61381, 0.27, None),  # 30
        (34.41765, 1.215, (1.79529, 48.23)),
        (16.48881, 6.877, (1.51387, 71.96)),
        (-33.44173, 0.284, None),
        (-29.37505, 0.8, (1.79653, 47.52)),
        (22.49067, 3.393, (1.53837, 74.1)),  # 35
        (-74.14385, 0.1, None),
        (41.49434, 4.178, (1.6202, 60.65)),
        (-26.18224, 0.8, (1.79731, 48.27)),
        (-102.43969, 10.0, None),
        (-140.73949, 0.8, (1.79918, 48.08)),  # 40
        (9.65709, 3.332, (1.7226, 28.87)),
        (897.46882, 5.0, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 12.13, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
