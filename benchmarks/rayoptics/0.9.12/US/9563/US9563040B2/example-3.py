"""Endoscope objective, 7 elements, 0.574 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.029  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.080806, -0.062208, 0.00978987, 0.00806216),
    5: (0.0, -0.000615673, -0.00860821, 0.00184745, -0.000168134),
    15: (0.0, 0.0575488, 0.0184501, -0.0143676, 0.00806216),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.515625, 1.9343),  # 1
    (-4.91864, 0.25, 1.7682),
    (0.80388, 0.741094, None),
    (-3.88773, 1.333333, 1.5163),
    (2.5754, 0.25042, None),  # 5
    (0.0, 0.625, 1.5163),
    (0.0, 0.05, None),
    (0.0, 0.310778, None),
    (786.25122, 1.015625, 1.816),
    (-3.62923, 0.166667, None),  # 10
    (3.0, 1.40625, 1.816),
    (-2.98777, 0.390625, 1.9343),
    (-65.80744, 0.477509, None),
    (4.8792, 1.32624, 1.5163),
    (-3.58578, 0.616667, None),  # 15
    (0.0, 0.833333, 1.5163),
    (0.0, 0.833333, 1.5163),
    (0.0, 0.0, None),  # 18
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
