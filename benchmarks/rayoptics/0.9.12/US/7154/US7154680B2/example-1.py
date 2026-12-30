"""Zoom lens, 11 elements, 6.3 to 30 mm, f/3.45 to 5.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.31  # no value depends on it

POSITIONS = {  # d6, d11, d14, d19, d22
    1: (0.8, 12.16, 6.29, 0.8, 7.91),
    2: (9.79, 3.17, 4.81, 2.28, 7.91),
    3: (12.48, 0.5, 0.6, 2.29, 12.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.931, 5.9171e-05, 2.90815e-06, -1.08556e-07, 2.24559e-09),
    17: (-29.246, -0.000570286, -1.28534e-05, 2.15879e-07, 2.23253e-10),
}  # fmt: skip


def rows(d6, d11, d14, d19, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (54.57, 0.9, 1.84666),  # 1
        (11.0, 1.81, None),
        (0.0, 10.0, 1.72916),
        (0.0, 0.1, None),
        (30.91, 1.72, 1.72916),  # 5
        (-14.405, d6, None),
        (-26.16, 0.8, 1.788),
        (14.011, 0.63, None),
        (457.967, 0.8, 1.788),
        (6.65, 1.24, 1.84666),  # 10
        (16.769, d11, None),
        (0.0, 0.2, None),
        (12.661, 1.05, 1.60342),
        (167.903, d14, None),
        (7.883, 2.1, 1.497),  # 15
        (418.441, 0.1, None),
        (24.648, 2.37, 1.48749),
        (-6.463, 0.8, 1.80518),
        (-8.662, d19, None),
        (-66.837, 0.8, 1.801),  # 20
        (5.161, 1.43, 1.497),
        (13.36, d22, None),
        (0.0, 1.53, 1.68893),
        (0.0, 1.0, None),
        (0.0, 0.69, 1.51633),  # 25
        (0.0, 0.92, None),  # 26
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
