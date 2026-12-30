"""Projection lens, 6 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (0.0, -0.2468749, 0.09824468, -0.9596039, 1.934428, -0.02892073, -3.368592, 3.533816, -1.243486, 0.02942689, 0.0178031, 0.009148347, 0.004276213),
    2: (-1.0, -0.2520147, 0.03742659, -0.07120096, -0.5156327, 1.881388, 1.64429, -7.581279, 5.296253, -0.2618076, -0.1503497, -0.07790301, -0.03779649),
    12: (0.0, 0.0, -0.06283461, 0.03795817, -0.05756677, -0.007368125, -0.03081068, 0.002564384, -0.03928465, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.0, -0.05997172, 0.07092891, -0.08315592, -0.00931925, -0.04649441, -0.0004620353, 0.002063738, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.791, 0.15, 1.491),  # 1
    (0.548, 1.21, None),
    (3.267, 0.26, 1.7495),
    (-4.447, 0.3, None),
    (0.0, 1.58, None),  # 5
    (-1.863, 0.06, 1.8052),
    (2.955, 0.04, None),
    (6.889, 0.41, 1.5891),
    (-1.511, 0.01, None),
    (2.365, 0.57, 1.4875),  # 10
    (-1.902, 0.01, None),
    (1.882, 0.28, 1.491),
    (5.371, 0.55, None),
    (0.0, 1.54, 1.5163),
    (0.0, -9.4503e-06, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
