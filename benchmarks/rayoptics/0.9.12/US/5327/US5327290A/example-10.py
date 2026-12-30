"""Zoom lens, 3 elements, 39.3 to 68.2 mm, f/4.1 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6
    1: (22.876, 10.839829),
    2: (18.367, 22.888425),
    3: (14.943, 38.747003),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.7563, -5.7377e-05, -2.8791e-07, -2.5981e-08, 7.1952e-10, -1.791e-11),
    2: (-1.95676, 3.2319e-05, 3.1975e-07, -2.9096e-09, -8.6424e-11, -1.6278e-12),
    4: (0.1348, 3.4973e-05, 1.3838e-07, 6.5555e-10, -9.2932e-12, 4.8225e-13),
    5: (1.5432, 5.5479e-05, -1.6122e-07, 2.2221e-09, -5.3141e-11, 2.6081e-13),
    6: (-3.2241, 2.6936e-05, 2.7385e-09, -2.5504e-09, 1.184e-11, 1.107e-14),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 6: radius (0 is flat), thickness, index."""
    return [
        (-51.463, 1.0, 1.8335),  # 1
        (-209.509, 5.349, None),
        (-334.805, 4.989, 1.5168),
        (-11.561, d4, None),
        (-24.139, 1.044, 1.7725),  # 5
        (144.891, d6, None),  # 6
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
