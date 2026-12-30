"""Miniature camera lens, 6 elements, 0.84 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.042  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-50.0, 0.091594, -0.043298, 0.0090611, -0.00096295, 5.3811e-05),
    3: (-1.0073, -0.042866, 0.3098, 0.33406, -1.1637, 0.6004),
    4: (-9.7639, 0.22056, -0.039971, 0.18526, -0.35313, 0.19096),
    5: (-4.6079, 0.57221, 1.3272, -8.1783, 25.511, -32.938),
    7: (-2.666, 0.075905, 0.44468, 2.6032, -38.162, 134.86),
    8: (-3.8839, -1.6438, 3.9491, -13.444, 21.046, 2.3469),
    9: (-20.091, -0.16831, -4.0405, 7.0058, -6.1198, -29.349),
    10: (-50.0, -0.098947, -0.067924, -0.19606, 0.3116, -0.13412),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (38.031, 0.4, 1.5831),
    (0.682, 0.6, None),
    (1.418, 0.9, 1.6347),
    (3.612, 0.19, None),  # 5
    (0.0, 0.05, None),
    (1.427, 0.74, 1.53048),
    (-0.376, 0.06, None),
    (-0.789, 0.46, 1.6347),
    (9.008, 0.65, None),  # 10
    (0.0, 0.41, 1.5163),
    (-10.0, 0.05, 1.514),
    (-10.0, -0.037355, None),  # 13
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
