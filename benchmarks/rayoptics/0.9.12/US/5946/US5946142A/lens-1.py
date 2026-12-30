"""Projection television lens with liquid cooling, 90.49 mm F/0.96, lens 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-14.205306, 1.27801e-06, -1.3574e-09, 3.77495e-13, -3.40452e-17),
    2: (1.5, -9.32634e-08, 1.54377e-10, -7.28237e-14, 2.08978e-17),
    3: (8.0, 2.38533e-06, 1.25739e-10, -1.02973e-13, 2.20148e-17),
    4: (8.3999996, 1.91166e-06, -5.03454e-10, 1.55701e-13, -1.27999e-17),
    8: (0.0, -1.74446e-07, 1.55853e-10, -1.07123e-13, 2.70771e-17),
    9: (-15.3, -2.64597e-07, 1.96982e-09, -1.17973e-12, 1.13858e-16),
    10: (0.0, 9.74735e-07, 1.85426e-09, -7.84582e-13, 4.27076e-17),
    11: (0.0, -1.34293e-06, 7.37058e-10, -1.53851e-13, 2.42038e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (91.403, 8.874, 1.49334),  # 1
    (280.37, 15.473, None),
    (-596.5, 9.2, 1.49334),
    (-590.0, 8.7068, None),
    (81.066, 25.0, 1.59137),  # 5
    (-235.0, 1.08, None),
    (-270.0, 4.0, 1.5889),
    (-450.0, 10.8, None),
    (18535.0, 8.4, 1.49334),
    (-225.0, 30.0, None),  # 10
    (-56.0, 3.405, 1.49334),
    (-58.0, 11.49, 1.44704),
    (0.0, 14.1, 1.56232),
    (-350.0, 0.0, None),  # 14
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
