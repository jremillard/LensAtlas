"""Zoom lens, 5 elements, 5.9 to 11.5 mm, f/3.62 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9
    1: (7.29, 6.56),
    2: (3.84, 8.37),
    3: (1.3, 10.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.269, 0.00623206, -0.000363433, 2.22372e-05, -6.6219e-07),
    6: (-3.18, 0.00424973, -0.000198823, 3.04193e-05, -2.69865e-06),
    9: (0.0, 0.00493949, -0.00013415, 0.000174837, -1.48151e-05),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (73.835, 1.2, 1.8061),  # 1
        (3.773, 1.6, None),
        (6.842, 1.7, 1.84666),
        (17.434, d4, None),
        (0.0, -0.2, None),  # 5
        (4.407, 1.8, 1.7433),
        (-200.0, 0.8, 1.80518),
        (5.242, 2.76, 1.48749),
        (-26.974, d9, None),
        (0.0, 1.3, 1.51633),  # 10
        (0.0, 1.18, None),  # 11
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
