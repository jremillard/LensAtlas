"""Zoom lens, 6 elements, 5.6 to 21.3 mm, f/2.95 to 4.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d2, d9, d15
    1: (27.719, 1.0, 1.001113),
    2: (4.808, 12.25, 1.001824),
    3: (1.846, 17.785, 1.001346),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00062293, 2.2312e-05, -2.6635e-07, 9.6658e-10),
    2: (0.0, -0.00092271, 1.0117e-05, 5.9055e-07, -1.3036e-08),
    6: (0.0, -0.00068242, 4.2598e-05, -3.668e-06, 1.8704e-07),
    7: (0.0, -0.00032785, 6.3607e-05, -5.5179e-06, 2.8183e-07),
    12: (0.0, 0.00057448, -0.00028415, 2.625e-05, -1.1729e-06),
    13: (0.0, 0.0026346, -0.00043696, 3.3701e-05, -1.2629e-06),
}  # fmt: skip


def rows(d2, d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-35.24, 1.2, 1.4931),  # 1
        (8.469, d2, None),
        (8.794, 2.582, 1.74754),
        (-25.73, 0.6, None),
        (0.0, 0.6, None),  # 5
        (-42.662, 0.8, 1.84666),
        (17.339, 8.811, None),
        (18.677, 2.126, 1.78578),
        (-72.376, d9, None),
        (21.04, 0.8, 1.7985),  # 10
        (6.402, 0.115, None),
        (5.787, 3.146, 1.5251),
        (69.497, 1.0, None),
        (0.0, 2.0, 1.5168),
        (0.0, d15, None),  # 15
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
