"""Zoom lens, 7 elements, 4.505 to 12.8915 mm, f/2.5359 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d19
    1: (13.05471, 3.13949, 1.2192),
    2: (4.91856, 8.57782, 1.2192),
    3: (2.0, 14.14762, 1.2192),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.00071162, 1.4779e-05, -6.237e-08, 2.8762e-08),
    12: (0.0, 0.0041399, 0.00014041, 4.6776e-05, -6.7224e-07),
}  # fmt: skip


def rows(d6, d12, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (124.1886, 0.5, 1.8061),  # 1
        (6.4891, 0.2, None),
        (8.8097, 0.5, 1.6935),
        (5.1613, 1.5167, None),
        (7.8189, 1.9968, 1.84666),  # 5
        (22.4795, d6, None),
        (0.0, 1.0, None),
        (5.749, 3.2514, 1.834),
        (-28.3433, 0.5, 1.84666),
        (4.4271, 0.0037, None),  # 10
        (3.8345, 2.186, 1.6935),
        (9.6822, d12, None),
        (28.5044, 1.687, 1.8061),
        (-18.4888, 0.5, None),
        (0.0, 0.8, 1.51633),  # 15
        (0.0, 1.5, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, d19, None),  # 19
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
