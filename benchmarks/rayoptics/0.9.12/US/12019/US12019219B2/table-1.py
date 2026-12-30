"""Wide-angle lens, 9 elements, 5.36 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.7806, 0.011013, -0.0023686, 0.0012524, -0.0018531, 0.00092103, -0.00019955),
    2: (-74.3199, -0.0068324, 0.0026508, 0.0017389, -0.0041446, 0.0022667, -0.00046417),
    3: (-5.4769, -0.0014006, 0.0074684, -0.0049271, 0.00073501, 0.0013676, -0.00041877),
    4: (11.7024, -0.0020118, -0.00084684, -0.0063609, 0.0020169, 0.0019844, -0.00064734),
    5: (-14.7632, -0.024814, 0.0088822, -0.014658, 0.0098241, -0.0021682, 8.1717e-05),
    6: (-6.1545, -0.018238, 0.012625, -0.011129, 0.007883, -0.0025962, 0.00030197),
    7: (-2.3474, -0.0056478, 0.0025989, -0.0012726, 0.00040849, -9.3331e-05, 8.697e-06),
    8: (-90.0, -0.013751, 0.003513, -0.0015864, 0.00024265, -7.7623e-07, -6.6486e-06),
    9: (-22.9487, -0.016347, 0.00046458, 0.00087568, -0.00077358, 0.0001819, -1.4379e-05),
    10: (74.3998, -0.030632, 0.011751, -0.0062603, 0.0015782, -0.00022014, 1.4912e-05),
    11: (-1.8833, 0.028541, -0.0085253, 0.00048774, 0.0001412, -1.4977e-05, -1.6695e-07),
    12: (-4.6056, 0.01728, -0.011389, 0.0041435, -0.00088737, 0.00010307, -4.7258e-06),
    13: (-0.4074, -0.020277, 0.00081392, 0.00023003, -8.4799e-05, 8.4869e-06, -3.6782e-07),
    14: (-89.2616, 0.010435, -0.0064623, 0.0015017, -0.0002101, 1.5765e-05, -4.8433e-07),
    15: (0.8456, -0.0034351, 4.7075e-05, 8.8031e-05, -1.3028e-05, 7.8146e-07, -1.5121e-08),
    16: (-6.1165, 0.00020549, -0.00033223, 0.00046819, -9.2056e-05, 6.7478e-06, -1.7512e-07),
    17: (88.9201, -0.032992, 0.0013927, 0.0002248, -2.7752e-05, 1.6091e-06, -4.5581e-08),
    18: (-5.3778, -0.018205, 0.0026382, -0.00024985, 1.4378e-05, -4.6339e-07, 6.1613e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.5984, 0.4004, 1.54),  # 1
    (10.2827, 0.1, None),
    (6.6409, 0.2367, 1.54),
    (7.4488, 0.1, None),
    (4.6387, 0.2, 1.64),  # 5
    (3.3575, 0.4119, None),
    (8.5421, 0.5221, 1.54),
    (16.6578, 0.3515, None),
    (8.619, 0.6993, 1.54),
    (-23.3455, 0.2007, None),  # 10
    (-3.4061, 0.2, 1.64),
    (-7.2931, 0.2424, None),
    (3.2787, 0.6045, 1.54),
    (15.4747, 0.6713, None),
    (-7.5205, 0.4111, 1.54),  # 15
    (-2.5019, 0.7356, None),
    (-35.0622, 0.4, 1.54),
    (1.9045, 0.5124, None),
    (0.0, 0.2, 1.52),
    (0.0, 0.3, None),  # 20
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
