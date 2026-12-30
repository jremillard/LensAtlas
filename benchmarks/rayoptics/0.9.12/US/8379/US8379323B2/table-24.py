"""Miniature camera lens, 6 elements, 4.04 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.663733, 0.0251538, 0.000212877, 0.0299447, -0.0158989, -0.035797, -0.0235137, 0.0),
    3: (-1.0, 0.0492106, 0.00914506, 0.0119571, -0.245779, 0.140465, -0.078584, 0.0),
    4: (-10.0, -0.0924554, 0.177181, -0.24997, 0.00165944, -0.0653869, 0.0646504, 0.0),
    5: (-1.0, -0.142742, 0.204054, -0.201879, 0.020255, 0.04334, 0.00314825, 0.0),
    6: (-10.0, -0.189669, 0.105684, -0.176775, 0.175293, -0.0680415, -0.00767698, 0.0),
    7: (-0.717383, -0.194107, 0.186597, -0.0967008, 0.0761765, -0.0209978, -0.00551006, 0.0),
    8: (-0.959763, -0.0339547, 0.121096, -0.010348, -0.024718, 0.0127925, -0.00329967, 0.0),
    9: (-0.0227883, -0.0173603, 0.0203108, -0.00711505, -0.000117205, 0.000576411, 0.0, 0.0),
    10: (1.43172, -0.0907539, -0.00236163, 0.0103063, -0.00236965, -0.000822315, 0.000207017, 0.0),
    11: (-1.0, -0.0268059, -0.0288723, 0.0303849, -0.0110453, 0.00134201, -4.20761e-06, 0.0),
    12: (-1.04522, 0.0662245, -0.0339234, 0.0080556, -0.000952251, -1.45925e-05, -9.57996e-06, 4.78302e-06),
    13: (-1.0, 0.048552, -0.022355, 0.00290855, 7.7824e-05, -3.02183e-05, -1.92467e-06, 3.45387e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.105, None),  # 1
    (2.71658, 0.415, 1.544),
    (-5.8599, 0.097, None),
    (-81.3008, 0.234, 1.634),
    (3.5992, 0.541, None),  # 5
    (-10.5922, 0.422, 1.544),
    (-1.99257, 0.154, None),
    (-1.27475, 0.896, 1.544),
    (-1.68928, 0.2, None),
    (3.0188, 0.585, 1.544),  # 10
    (19.0259, 0.905, None),
    (-1.6148, 0.35, 1.634),
    (-8.1037, 0.4, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.286, None),  # 15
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
