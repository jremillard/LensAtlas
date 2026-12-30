"""Endoscope objective with zoom, 6 elements, 1.07 to 1.7 mm, f/7.2 to 11.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.054  # no value depends on it

POSITIONS = {  # d6, d9, d20
    1: (0.2, 1.30746, -0.0323),
    2: (1.20746, 0.3, 0.0883),
}

ASPHERES = {  # surface: K, A4, A6
    10: (0.0, -0.086636, -0.034303),
}  # fmt: skip


def rows(d6, d9, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, 1.883),  # 1
        (0.5012, 0.6125, None),
        (0.0, 0.9539, 1.618),
        (-1.1459, 0.05, None),
        (2.6528, 0.5, 1.51633),  # 5
        (-2.7819, d6, None),
        (0.0, 0.1, None),
        (-2.4333, 0.3, 1.883),
        (1.6593, d9, None),
        (1.2526, 0.7, 1.883),  # 10
        (-2.1707, 0.1757, None),
        (-1.6001, 0.2995, 1.84666),
        (3.576, 0.2, None),
        (0.0, 0.62, 1.514),
        (0.0, 0.03, None),  # 15
        (0.0, 0.4, 1.52287),
        (0.0, 1.1229, None),
        (0.0, 1.2, 1.51633),
        (0.0, 0.5, 1.51633),
        (0.0, d20, None),  # 20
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
print(json.dumps(out))
