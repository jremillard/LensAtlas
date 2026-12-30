"""Miniature camera lens, 8 elements, 6.727 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0043529, -0.005248, 0.011331, -0.018042, 0.017311, -0.010687, 0.0042465, -0.0010582, 0.00015098, -9.4704e-06),
    2: (0.0, 0.00011275, -0.014085, 0.02684, -0.032573, 0.024175, -0.011228, 0.0031764, -0.00049646, 3.2509e-05),
    3: (0.0, -0.010323, 0.0017281, -0.0077723, 0.0084984, -0.0060506, 0.0026759, -0.0006368, 6.811e-05, -1.8468e-06),
    4: (0.0, -0.026717, 0.010922, 0.0054654, -0.018104, 0.016855, -0.0084451, 0.0025115, -0.00042926, 3.3344e-05),
    5: (0.0, -0.018094, 0.034748, -0.034719, 0.032084, -0.025685, 0.014907, -0.00545, 0.0010908, -8.9534e-05),
    6: (0.0, 0.0062978, 0.02207, -0.04412, 0.057842, -0.050354, 0.028267, -0.0097178, 0.0018475, -0.0001461),
    7: (0.0, 0.00090991, -0.040277, 0.096028, -0.14019, 0.12704, -0.072249, 0.025168, -0.0049113, 0.00041188),
    8: (0.0, -0.0098423, -0.0061964, 0.009453, -0.01509, 0.0133, -0.0072423, 0.0023923, -0.00043871, 3.3931e-05),
    9: (0.0, -0.0068461, -0.04233, 0.079345, -0.097256, 0.076456, -0.039116, 0.012453, -0.0022366, 0.00017234),
    10: (0.0, -0.0049384, -0.04053, 0.04203, -0.023551, 0.007522, -0.0012233, 3.4165e-05, 1.7069e-05, -1.6866e-06),
    11: (0.0, 0.01204, -0.05847, 0.0437, -0.021515, 0.007182, -0.0016172, 0.000237, -2.083e-05, 8.5061e-07),
    12: (0.0, 0.0083499, -0.023925, 0.0107, -0.0028867, 0.00049746, -4.803e-05, 1.664e-06, 7.9676e-08, -6.0249e-09),
    13: (0.0, -0.021065, 0.00074224, -0.0016784, 0.00089724, -0.00020672, 2.5117e-05, -1.6453e-06, 5.254e-08, -5.9232e-10),
    14: (0.0, -0.019169, 0.0018789, -0.0013908, 0.00053734, -0.00010372, 1.144e-05, -7.4548e-07, 2.7097e-08, -4.2636e-10),
    15: (0.0, -0.046168, 0.011323, -0.0018894, 0.00023828, -2.0679e-05, 1.1658e-06, -4.0665e-08, 7.977e-10, -6.7343e-12),
    16: (0.0, -0.041896, 0.0090533, -0.0013204, 0.00012254, -7.3469e-06, 2.7979e-07, -6.4047e-09, 7.7937e-11, -3.67e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.45002, 0.717, 1.5315),  # 1
    (3.79117, 0.31, None),
    (4.491, 0.539, 1.7725),
    (14.72618, 0.037, None),
    (19.05564, 0.3, 1.6613),  # 5
    (6.24775, 0.378, None),
    (77.54421, 0.605, 1.5444),
    (-14.51162, 0.388, None),
    (-6.41248, 0.354, 1.67),
    (-15.6069, 0.209, None),  # 10
    (10.40881, 0.472, 1.5346),
    (46.42478, 0.605, None),
    (16.03309, 0.874, 1.67),
    (44.92545, 0.382, None),
    (-12.18257, 0.613, 1.5346),  # 15
    (5.30055, 0.3, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.524, None),  # 18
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
