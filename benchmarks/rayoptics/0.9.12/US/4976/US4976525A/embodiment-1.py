"""Projection lens, 7 elements, 100 mm, f/1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.217151, -2.08279e-07, -2.32426e-11, -6.73328e-15, -4.10774e-18),
    2: (0.0002561, 1.54313e-07, 5.00183e-12, -4.5628e-15, -3.63887e-19),
    3: (0.0026903, 2.38347e-07, -9.12015e-11, 5.46568e-14, -3.68011e-18),
    4: (0.0194803, -1.4612e-07, -5.43556e-12, 9.5048e-15, 1.27981e-18),
    11: (-0.0135108, 8.36018e-07, -9.6864e-11, 3.42831e-13, -2.38327e-16),
    12: (-0.00758191, 9.41042e-07, -5e-10, 1.02137e-12, -4.45e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (178.42, 6.43, 1.49217),  # 1
    (428.57, 35.19, None),
    (-96.43, 5.71, 1.49217),
    (-95.664, 13.33, None),
    (394.3, 22.64, 1.59143),  # 5
    (-72.15, 2.5, 1.72311),
    (-642.64, 1.5, None),
    (69.686, 20.29, 1.59143),
    (-751.86, 24.04, None),
    (636.07, 5.0, 1.49217),  # 10
    (-587.77, 31.97, None),
    (-39.477, 3.0, 1.49217),
    (0.0, 3.76, None),
    (0.0, 12.19, 1.54),
    (0.0, 0.4862702, None),  # 15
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
