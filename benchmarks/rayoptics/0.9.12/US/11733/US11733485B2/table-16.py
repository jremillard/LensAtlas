"""Miniature camera lens, 5 elements, 1.45 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.072  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-5.4531, -0.65122, 43.265, -2856.6, 101180.0, -2282800.0, 32587000.0, -285920000.0, 1406900000.0, -2973900000.0),
    2: (1.017, -15.682, 217.87, -6448.9, 179280.0, -3495900.0, 44683000.0, -356400000.0, 1606800000.0, -3125600000.0),
    3: (-9.855, -7.2375, 160.24, -11253.0, 485590.0, -13136000.0, 224990000.0, -2369200000.0, 13988000000.0, -35453000000.0),
    4: (19.347, -1.0175, -90.767, 8342.7, -494510.0, 18436000.0, -425310000.0, 5946000000.0, -46192000000.0, 153820000000.0),
    6: (-0.3412, 7.3133, 394.42, -39898.0, 2839000.0, -122730000.0, 3292200000.0, -53418000000.0, 480010000000.0, -1832200000000.0),
    7: (-14.0617, -21.613, 804.92, -22444.0, 477590.0, -7039700.0, 68974000.0, -426560000.0, 1499600000.0, -2275700000.0),
    8: (61.2396, -2.8979, 96.73, -2650.5, 50354.0, -615040.0, 4724800.0, -22042000.0, 56876000.0, -62410000.0),
    9: (7.0632, 0.51296, -18.025, 147.88, 512.07, -14598.0, 96429.0, -318270.0, 538720.0, -375070.0),
    10: (23.2508, 1.0346, -31.919, 336.2, -1793.1, 5254.4, -7441.5, 1152.5, 5884.3, 228.81),
    11: (89.4672, -0.9536, -1.236, 27.59, -201.55, 956.98, -3108.6, 6834.0, -9027.6, 5420.6),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.8443, 0.2364, 1.54),  # 1
    (0.8351, 0.025, None),
    (0.5393, 0.2699, 1.54),
    (-1.2481, 0.025, None),
    (0.0, 0.1709, None),  # 5
    (-0.2435, 0.2293, 1.67),
    (-0.4104, 0.025, None),
    (-3.5426, 0.21, 1.67),
    (-4.924, 0.0319, None),
    (-5.3758, 0.2275, 1.64),  # 10
    (-6.0488, 2.3646, None),  # 11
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
