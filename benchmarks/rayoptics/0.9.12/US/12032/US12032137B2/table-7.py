"""Camera lens, 5 elements, 16.85 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.89  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.4866, 0.0034195, -6.1979e-05, 3.1983e-05, -4.4732e-06, -1.7555e-06, 7.8515e-07, -1.4105e-07, 1.0593e-08, -2.766e-10),
    2: (99.0, -0.0033463, 0.0050214, -0.0023548, 0.00073268, -0.00017054, 2.6625e-05, -2.4944e-06, 1.2474e-07, -2.5459e-09),
    3: (1.8619, -0.026041, 0.013543, -0.0047088, 0.0011907, -0.00022222, 2.8861e-05, -2.3368e-06, 1.0262e-07, -1.8379e-09),
    4: (-1.5931, -0.025731, 0.011432, -0.0036804, 0.0009627, -0.00019817, 3.2602e-05, -3.8534e-06, 2.4729e-07, -4.7979e-09),
    5: (-8.4648, -0.003396, 0.0010224, -0.00028577, -3.0759e-05, 1.9471e-05, -3.6521e-06, 6.6124e-07, -1.3768e-07, 1.1644e-08),
    6: (9.0497, -0.01312, 0.0051281, -0.0015641, -8.4593e-05, 0.0001819, -5.9026e-05, 1.0392e-05, -1.0542e-06, 4.8452e-08),
    7: (99.0, -0.022762, 0.01093, -0.0026058, -0.00086804, 0.00086166, -0.00031513, 6.6006e-05, -7.7156e-06, 3.8155e-07),
    8: (1.779, -0.018663, 0.011317, -0.0029246, -0.00034314, 0.00079652, -0.00039872, 0.00011123, -1.6704e-05, 1.0432e-06),
    9: (-99.0, -0.038667, 0.0053032, 0.0011052, -0.0012833, 0.00065733, -0.00021272, 4.4802e-05, -5.3336e-06, 2.6574e-07),
    10: (-56.9922, -0.032277, 0.0051415, -0.00017383, -0.00034212, 0.00017335, -4.8077e-05, 8.5477e-06, -8.766e-07, 4.0231e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.8327, 1.6, 1.54),  # 1
    (-35.3776, 0.06, None),
    (28.4935, 0.468, 1.65),
    (3.6821, 1.444, None),
    (6.4406, 0.892, 1.68),  # 5
    (64.3339, 0.599, None),
    (21.5204, 0.9293, 1.62),
    (5.6401, 1.4743, None),
    (13.7287, 0.4731, 1.54),
    (10.0567, 5.7775, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 1.2906, None),  # 12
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
