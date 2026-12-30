"""Wide-angle lens, 5 elements, 2.96 mm, f/2.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-0.8813, -0.072634, 1.4305, -25.123, 250.01, -1552.9, 6040.7, -14314.0, 18887.0, -10641.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-99.0, -0.1614, 0.2572, -4.7691, 42.072, -233.19, 782.99, -1540.3, 1636.5, -728.36, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-99.0, -0.093916, 1.2967, -12.879, 87.519, -379.08, 1021.4, -1642.7, 1442.1, -532.64, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (7.3479, -0.027575, 0.34143, 1.1179, -15.485, 77.597, -225.03, 388.78, -366.51, 144.1, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (18.7826, -0.49722, 5.7565, -100.48, 1169.1, -9225.1, 51035.0, -202360.0, 581540.0, -1212400.0, 1814100.0, -1897700.0, 1317100.0, -544710.0, 101580.0),
    7: (-74.3516, -0.045755, -3.5972, 51.148, -436.43, 2455.7, -9580.8, 26656.0, -53626.0, 78171.0, -81735.0, 59720.0, -28937.0, 8351.6, -1086.3),
    8: (11.9866, 0.0044001, -1.018, 8.5513, -44.691, 152.94, -362.22, 612.57, -749.77, 664.82, -422.25, 186.91, -54.653, 9.4665, -0.73387),
    9: (-1.0774, 0.24266, -1.7039, 9.6797, -37.241, 95.468, -167.82, 207.04, -181.27, 112.79, -49.414, 14.871, -2.9213, 0.33663, -0.017212),
    10: (43.8405, -0.14797, -0.13584, 0.015611, 0.50561, -0.81221, 0.66429, -0.34446, 0.12167, -0.030073, 0.0052146, -0.0006224, 4.8739e-05, -2.2547e-06, 4.6693e-08),
    11: (-0.9732, -0.3624, 0.15119, -0.017311, -0.00064352, -0.027297, 0.035283, -0.022051, 0.0085094, -0.0021831, 0.00038044, -4.462e-05, 3.3769e-06, -1.491e-07, 2.9196e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6836, 0.4381, 1.55),  # 1
    (95.234, 0.1194, None),
    (21.0626, 0.2, 1.68),
    (3.8384, 0.1399, None),
    (0.0, 0.0772, None),  # 5
    (5.9026, 0.3376, 1.55),
    (4.8822, 0.3157, None),
    (-8.1485, 0.5458, 1.55),
    (-1.0433, 0.4063, None),
    (16.4834, 0.3948, 1.54),  # 10
    (1.1109, 0.3431, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4698, None),  # 13
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
