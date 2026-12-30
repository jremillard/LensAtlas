"""Miniature camera lens, 6 elements, f/1.763. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.042713, -0.0005523, 0.0041846, -0.0081689, 0.0093553, -0.0058116, 0.0018704, -0.00024748, 0.0, 0.0),
    2: (2.0176, -0.019652, 0.015413, -0.0081151, 0.0029954, -0.00092552, 0.00025484, -5.1008e-05, 0.0, 0.0),
    3: (3.3834, -0.045379, 0.044516, -0.025033, 0.011097, -0.0036126, 0.00078076, -8.4404e-05, 0.0, 0.0),
    4: (3.1891, -0.033888, 0.028843, 0.0079144, -0.031679, 0.031321, -0.014293, 0.0027664, 0.0, 0.0),
    5: (9.8884, -0.025719, 0.0016818, 0.00057673, -0.0075239, 0.0084359, -0.0041354, 0.00080641, 0.0, 0.0),
    6: (0.071851, -0.039139, 0.026837, -0.021831, 0.0090512, -0.0019386, -5.4257e-06, 5.1609e-05, 0.0, 0.0),
    7: (-7.5159, -0.089429, 0.030042, -0.00023936, -0.0095902, 0.0059891, -0.0016756, 0.00017709, 0.0, 0.0),
    8: (-55.311, -0.04584, -0.013084, 0.021208, -0.01319, 0.0047093, -0.00086362, 6.1954e-05, 0.0, 0.0),
    9: (-73.729, 0.01353, -0.0098932, 0.00052625, 0.0011264, -0.00082778, 0.00029887, -5.841e-05, 5.8447e-06, -2.3352e-07),
    10: (-8.6356, 0.017309, -0.010087, 0.006499, -0.0034125, 0.0010547, -0.00018911, 1.9208e-05, -1.0045e-06, 2.0355e-08),
    11: (-1.4917, -0.054405, 0.013547, -0.00097108, -7.6644e-05, 2.3041e-05, -2.3478e-06, 1.2796e-07, -3.4678e-09, 3.1653e-11),
    12: (-10.683, -0.049714, 0.016446, -0.0040287, 0.00068176, -7.6647e-05, 5.1549e-06, -1.6358e-07, 2.4275e-11, 8.8283e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.081, 0.9, 1.5439),  # 1
    (8.603, 0.162, None),
    (7.565, 0.3, 1.6713),
    (3.422, 0.439, None),
    (7.849, 0.683, 1.5835),  # 5
    (7.007, 0.283, None),
    (4.707, 0.303, 1.615),
    (5.297, 0.588, None),
    (11.866, 0.766, 1.5439),
    (-2.417, 0.528, None),  # 10
    (-5.436, 0.35, 1.5352),
    (2.215, 0.3, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.69, None),  # 14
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
# From surface 12, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[11:-1])
out["f"] = focal_length(lens)
print(json.dumps(out))
