"""Zoom lens, 4 elements, 3.219 to 8.487 mm, f/2.8 to 4.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.16  # no value depends on it

POSITIONS = {  # d2, d7, d11
    1: (5.83321, 0.65023, 0.502912),
    2: (3.29698, 2.25107, 0.504151),
    3: (1.52569, 5.19828, 0.50677),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.0044963, 0.0011928, -6.1456e-05),
    2: (0.0, -0.0059954, 0.0018182, 5.4713e-06),
    4: (-1.992, 0.0068196, -0.00046381, 0.0),
    5: (0.0, 0.011181, -0.001202, 8.4288e-05),
    7: (3.1471, -0.013938, 0.0046177, -0.0015879),
    9: (-0.7915, 0.006563, -0.001163, 7.055e-05),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-7.898, 0.67, 1.52542),  # 1
        (6.245, d2, None),
        (0.0, 0.75, None),
        (2.581, 1.4, 1.52542),
        (-3.679, 1.02, None),  # 5
        (-8.795, 0.99, 1.60687),
        (3.222, d7, None),
        (19.576, 0.88, 1.52542),
        (-7.913, 1.4, None),
        (0.0, 0.5, 1.51633),  # 10
        (0.0, d11, None),  # 11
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
