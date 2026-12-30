"""Miniature camera lens, 4 elements, 0.81 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.041  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.10572994, -0.014511614, -0.00082275486, 7.4822961e-05, 5.5450015e-05, 1.5512504e-05, 1.3820089e-07, -9.7377135e-07, -3.5463414e-07, -9.1751302e-08, 4.7787754e-10, 7.3833996e-09, 2.5888323e-09, 1.0725811e-09, -7.1090664e-11, -9.5337422e-11, -2.4643085e-11, 7.2288237e-12),
    4: (-1.0, 0.014746897, 0.061707903, -0.05561302, 0.023650277, 0.016138478, 0.003957026, -0.00063677421, -0.0012622915, -0.00084163596, -0.00040984068, -0.00013854081, -1.5190011e-05, 1.2374085e-05, 2.5380425e-05, 1.7099305e-05, 6.6488224e-06, -1.3937471e-06, -2.0530833e-06),
    5: (-1.0, 0.0028618006, -0.041290899, 0.068938755, 0.00059760074, -0.0034264438, -0.0015076591, -0.0012826369, -0.00041414825, 0.0004617806, 0.00023122477, 7.8202345e-05, 1.8038899e-05, -3.4388779e-06, -8.8918236e-06, -1.0600309e-05, -1.2048219e-05, -1.4939586e-06, 3.4885641e-06),
    6: (-1.0, -0.044508168, 0.2956695, -0.28515491, -0.074221962, 0.14897478, 0.19538288, 0.061023606, -0.11435025, -0.30190663, -0.39962356, -0.25158341, 0.27264327, 0.29335206, 1.500275, -0.33700777, 0.9160818, -3.1046149, 1.2060746),
    8: (-1.0, -0.034147945, -0.15052747, -0.80961634, 4.2801406, -4.545591, -7.3738606, -0.93612011, 29.52963, 36.131899, -46.592381, -107.9329, -62.966743, 72.629892, 213.24787, 563.16318, 50.871344, -2581.8436, 1932.4258),
    9: (-1.0, 0.018753326, -0.040177622, 0.010994458, -0.019886408, 0.036483657, 0.0070061266, -0.028268371, -0.031403816, -0.015612323, 0.0065931647, 0.019740956, 0.01833609, 0.0095611467, -0.0021092848, -0.01062588, -0.011410705, -0.0062574343, 0.010712433),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.1441, 1.25, 1.755),  # 1
    (5.1291, 2.6558, None),
    (-2.086, 1.1665, 1.53391),
    (2.0476, 0.5611, None),
    (1.6043, 2.5527, 1.6336),  # 5
    (31.4099, 0.2897, None),
    (0.0, 0.2039, None),
    (-14.5885, 1.7468, 1.53391),
    (-0.8756, 1.0, None),
    (0.0, 0.7, 1.5168),  # 10
    (0.0, 0.3712, None),  # 11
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
print(json.dumps(out))
