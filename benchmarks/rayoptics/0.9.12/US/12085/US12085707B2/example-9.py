"""Wide-angle lens, 12 elements, 0.801 mm, f/3.555 to 3.603. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.04  # no value depends on it

POSITIONS = {  # object distance, d7, d9
    1: (12.5, 0.294, 1.26851),
    2: (2.1, 1.0808, 0.48171),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.4408, -0.11358, 0.013043, -0.028998),
    8: (0.2651, -0.015431, 0.0068384, 0.0),
    16: (0.0, 0.12142, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.25, 1.883),  # 1
        (0.8666, 0.5899, None),
        (-67.891, 0.4204, 1.62004),
        (-11.648, 0.225, None),
        (-1.9029, 0.25, 1.804),  # 5
        (2.7315, 0.6194, 1.80518),
        (-3.0429, d7, None),
        (1.7618, 0.4866, 1.51633),
        (2.1, d9, None),
        (1.8693, 0.8282, 1.63854),  # 10
        (-1.266, 0.25, 1.801),
        (255.5774, 0.1, None),
        (0.0, 0.1, None),
        (1.5979, 0.819, 1.801),
        (0.7863, 0.65, 1.497),  # 15
        (2.2032, 0.2, None),
        (1.4729, 0.85, 1.497),
        (-2.4872, 0.3, 1.816),
        (-9.6848, 0.2, None),
        (0.0, 0.4, 1.494),  # 20
        (0.0, 0.6, None),
        (3.186, 0.561, 1.76182),
        (0.0, 0.3, 1.51633),
        (0.0, 0.0259, None),  # 24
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
