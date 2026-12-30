"""Telephoto lens, 4 elements, 14.45 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.74  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.46871, 0.0014459, 0.00079095, -0.00034051, 9.2295e-05, -1.111e-05, 1.1671e-07, 0.0),
    2: (15.051, -0.011054, 0.0088322, -0.0036825, 0.00061267, -3.8334e-05, 1.9404e-07, 0.0),
    4: (17.537, -0.0092149, 0.011551, -0.0041861, 0.00053452, -2.7072e-07, -7.3962e-07, 0.0),
    5: (0.16928, 0.0044154, 0.012609, -0.0037576, 0.0059258, -0.0050239, 0.0012513, 0.0),
    6: (-117.81, -0.01645, -0.0061566, 0.010979, -0.0051127, -0.0043718, 0.0034951, -0.00067317),
    7: (-9.272, -0.023403, 0.0070157, -0.020888, 0.011339, -0.0025955, 0.001262, -0.0019292),
    8: (-1.6159, -0.038835, -0.0018808, -0.0023734, 0.0011325, -0.0043391, 0.0048592, -0.0033415),
    9: (2.2701, -0.0039788, 0.00066173, 1.1673e-05, 0.0010595, -2.7232e-05, -0.00044092, 0.00012163),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.724, 1.913, 1.54),  # 1
    (16.549, 0.099, None),
    (0.0, 0.016, None),
    (10.926, 0.952, 1.66),
    (3.687, 0.459, None),  # 5
    (18.213, 1.243, 1.54),
    (4.98, 0.436, None),
    (-3.393, 1.341, 1.66),
    (-3.821, 1.776, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 4.2, None),  # 11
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
