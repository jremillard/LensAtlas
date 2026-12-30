"""Wide-angle lens, 7 elements, 2.912 mm, f/1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (83.71, 0.0051623, -0.00078492, 0.00011373, -1.2648e-05, 9.7885e-07, -5.0324e-08, 1.6448e-09, -3.1192e-11, 2.6535e-13),
    5: (0.30844, 0.0060247, 0.00028136, -0.00067233, 0.0003317, -8.7346e-05, 1.3824e-05, -1.3131e-06, 6.9244e-08, -1.5562e-09),
    6: (35.727, -0.0021389, -0.00055474, 0.00028211, -9.2977e-05, 1.8459e-05, -2.2263e-06, 1.5587e-07, -5.4669e-09, 6.2426e-11),
    7: (-12.814, -0.0044949, 0.00037908, 3.3815e-05, -3.4717e-05, 1.2534e-05, -2.5458e-06, 3.0077e-07, -1.9261e-08, 5.2431e-10),
    10: (-56.11, -0.00075603, 0.00029278, -0.0004306, 0.00021951, -6.6536e-05, 1.2883e-05, -1.4905e-06, 8.5665e-08, -1.3862e-09),
    11: (-3.9559, -0.014202, 0.0047126, -0.00057646, -0.00021398, 9.1162e-05, -1.6839e-05, 1.8142e-06, -1.127e-07, 3.0568e-09),
    12: (-3.9559, -0.014202, 0.0047126, -0.00057646, -0.00021398, 9.1162e-05, -1.6839e-05, 1.8142e-06, -1.127e-07, 3.0568e-09),
    13: (-6.9638, -0.0050944, 0.0020952, -0.00060839, 0.0001054, -1.286e-05, 1.0842e-06, -5.605e-08, 1.3168e-09, 3.3519e-13),
    14: (-3.772, -0.0048025, 0.0013035, -0.00023221, 3.3171e-05, -3.4737e-06, 2.4716e-07, -1.1559e-08, 3.4292e-10, -4.8174e-12),
    15: (-107.26, -0.0061399, 0.0016799, -0.00029271, 4.241e-05, -4.1272e-06, 2.6642e-07, -1.1196e-08, 2.7786e-10, -2.3607e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -12.423, None),  # 1
    (16.714, 0.931, 1.7725),
    (4.737, 2.133, None),
    (43.261, 0.626, 1.5365),
    (4.518, 2.24, None),  # 5
    (-21.439, 4.882, 1.6604),
    (-7.64, 0.848, None),
    (17.852, 1.5, 1.497),
    (-5.106, 0.05, None),
    (13.151, 2.366, 1.5365),  # 10
    (-9.879, 0.0, None),
    (-9.879, 0.928, 1.6604),
    (4.754, 0.788, None),
    (5.404, 1.87, 1.5365),
    (-12.251, 0.7, None),  # 15
    (0.0, 0.9, 1.5168),
    (0.0, 3.176, None),  # 17
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))
