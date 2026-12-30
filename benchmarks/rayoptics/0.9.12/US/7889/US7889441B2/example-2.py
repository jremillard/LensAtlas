"""Miniature camera lens, 4 elements, 4.88 mm, f/2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-5.971, -0.014841, -0.00773701, -0.00159032, -0.000815203, 0.0),
    2: (-5.7631, -0.0366858, 0.00297241, -0.00314422, 0.0, 0.0),
    4: (-3.2455, -0.011486, 0.0117678, -0.00340949, 0.000401634, 0.0),
    5: (4934.8764, 0.0139968, -0.0122754, 0.00652061, -0.00103797, 0.0),
    6: (-6.1595, -0.0650095, 0.036239, -0.015828, 0.00411881, -0.000380797),
    7: (-48.6424, -0.0699085, 0.00680381, 0.000785539, -9.70458e-05, 0.0),
    8: (-4.5152, -0.0427646, 0.00736195, -0.00104778, 8.2365e-05, -2.623e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.4768, 1.4238, 1.62263),  # 1
    (-2.2394, 0.1651, None),
    (-10.7704, 0.7438, 1.68893),
    (2.6433, 0.4632, None),
    (-126.6162, 1.55, 1.5312),  # 5
    (-1.7743, 0.3093, None),
    (5.5604, 0.6732, 1.54353),
    (1.3556, 0.362, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.8668, None),  # 10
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
