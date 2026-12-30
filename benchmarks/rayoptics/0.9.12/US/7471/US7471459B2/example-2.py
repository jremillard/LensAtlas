"""Zoom lens, 5 elements, 6.276 to 18.198 mm, f/3.25 to 5.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (11.19, 3.56, 4.21),
    2: (4.99, 4.37, 6.63),
    3: (1.5, 4.93, 11.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.549, -0.000109327, -1.4388e-05, 1.34815e-07, -5.73863e-09),
    6: (-0.795, 0.00148463, 3.05264e-05, 1.15726e-05, -1.32653e-07),
    8: (0.0, 0.00240186, 0.000276882, -3.25134e-05, 9.56196e-06),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-68.489, 1.0, 1.8061),  # 1
        (4.409, 1.19, None),
        (8.039, 1.67, 2.00069),
        (23.572, d4, None),
        (0.0, -0.5, None),  # 5
        (3.689, 3.79, 1.497),
        (-10.025, 1.0, 1.84666),
        (-28.095, d8, None),
        (-4.148, 0.8, 1.883),
        (-5.287, d10, None),  # 10
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.59, None),  # 14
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
