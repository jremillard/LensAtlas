"""Wide-angle lens, 7 elements, 4.4 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.0452457, -0.02477181, 0.01961904, -0.01092245, 0.003863679, -0.0008106996, 8.793756e-05, -3.605753e-06, 0.0),
    2: (0.0, 0.1232449, -0.1260414, 0.1411829, -0.1191134, 0.0688752, -0.02635316, 0.006313591, -0.000852865, 4.951942e-05),
    3: (0.0, -0.06563795, -0.003235814, 0.01729026, -0.02986169, 0.01619045, -0.002687343, 0.0, 0.0, 0.0),
    4: (0.0, -0.1788268, 0.1888867, -0.2714651, 0.2699365, -0.1741839, 0.06438229, -0.00917404, 0.0, 0.0),
    6: (0.0, -0.006306931, -0.02978411, 0.04484594, -0.0750554, 0.07983201, -0.05613797, 0.02200093, -0.0033114, 0.0),
    7: (1.16008, -0.01940203, -0.0557336, 0.1219389, -0.1720386, 0.1327834, -0.05371068, 0.008885905, 0.0, 0.0),
    8: (0.0, -0.2447296, 0.5765549, -0.8833727, 0.911728, -0.5962258, 0.2488271, -0.06439588, 0.009402568, -0.0005890989),
    9: (0.0, -0.1907674, 0.3298917, -0.4810124, 0.4369755, -0.2408871, 0.083087, -0.01768828, 0.002138053, -0.0001127),
    10: (0.0, 0.1990556, -0.2298531, 0.1707564, -0.09939413, 0.04469144, -0.01450079, 0.003114872, -0.0003920862, 2.167066e-05),
    11: (0.0, 0.08264007, 0.03069952, -0.06067394, 0.03359879, -0.01027226, 0.001967455, -0.0002398809, 1.719869e-05, -5.521979e-07),
    12: (-10.29164, 0.01425841, -0.04179367, 0.0229671, -0.01052842, 0.003178948, -0.0005772426, 6.518515e-05, -4.57474e-06, 1.567767e-07),
    13: (-10.16349, -0.0243439, -0.002718155, -0.0005721783, 0.0005451369, -0.0001214556, 1.547402e-05, -1.199657e-06, 4.700516e-08, -5.612048e-10),
    14: (0.0, -0.1657659, 0.08927413, -0.02675007, 0.004938124, -0.0005781267, 4.3088e-05, -1.984441e-06, 5.156073e-08, -5.786064e-10),
    15: (0.0, -0.09971469, 0.03949802, -0.009147045, 0.00130891, -0.000121854, 7.405286e-06, -2.838135e-07, 6.249697e-09, -6.07122e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-12.96325, 0.5075, 1.544),  # 1
    (-4.4257, 0.015, None),
    (2.3397, 0.3079, 1.671),
    (1.9283, 0.2889, None),
    (0.0, 0.26, None),  # 5
    (7.0615, 0.7678, 1.535),
    (-3.1896, 0.7176, None),
    (-1.7928, 0.3501, 1.671),
    (-4.8142, 0.015, None),
    (-17.8554, 0.6468, 1.544),  # 10
    (-3.143, 0.1772, None),
    (1.6163, 0.5695, 1.671),
    (1.584, 0.5707, None),
    (60.4935, 0.7, 1.535),
    (4.3189, 0.3, None),  # 15
    (0.0, 0.21, 1.517),
    (0.0, 0.4682, None),  # 17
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
