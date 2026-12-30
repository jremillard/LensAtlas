"""Miniature camera lens, 5 elements, 3.93 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.4726951, -0.002482468, 0.1568026, -0.4540849, 0.853695, -0.9527863, 0.5879519, -0.1595, 0.0, 0.0),
    3: (0.0, -0.1254394, 0.2417127, -0.4426186, 0.6266254, -0.5548048, 0.2463519, -0.0454397, 0.0, 0.0),
    4: (10.00008, -0.2444044, 0.8326968, -1.583368, 2.322305, -2.178206, 1.12968, -0.2330586, 0.0, 0.0),
    5: (-8.332713, -0.0979951, 0.2944891, 0.8110366, -3.953553, 7.887309, -7.762167, 3.210163, 0.0, 0.0),
    6: (0.0, -0.1540347, -0.6526134, 3.756337, -10.94578, 12.98693, 8.800188, -43.8772, 47.21995, -17.5),
    7: (0.0, -0.1487336, -0.03990952, 0.4335981, -2.027196, 5.000961, -7.044935, 5.698956, -2.432795, 0.4214481),
    8: (0.0, 0.008156777, -0.1224879, 0.144522, -0.1292895, 0.0575074, -0.005498373, -0.002478901, 0.0003777081, 2.95302e-05),
    9: (-3.698988, -0.003934181, -0.1247836, 0.1948506, -0.1821976, 0.1194737, -0.04988675, 0.01211943, -0.001534305, 7.674029e-05),
    10: (-0.8514554, -0.1394455, 0.02372341, 0.05992698, -0.04147759, 0.01182572, -0.001419348, -2.583688e-05, 2.262848e-05, -1.56329e-06),
    11: (-9.125963, -0.1163086, 0.06679563, -0.02960548, 0.009252368, -0.001999238, 0.0002832885, -2.50656e-05, 1.34096e-06, -3.733894e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4756, None),  # 1
    (1.366, 0.647, 1.544),
    (4.923, 0.1222, None),
    (15.3559, 0.205, 1.671),
    (3.7822, 0.296, None),  # 5
    (9.7439, 0.31, 1.661),
    (15.1618, 0.5666, None),
    (-7.2545, 0.6402, 1.544),
    (-1.1599, 0.1821, None),
    (-4.8816, 0.471, 1.535),  # 10
    (1.4023, 0.3, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.6056, None),  # 13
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
