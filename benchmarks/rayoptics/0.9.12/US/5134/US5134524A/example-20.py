"""Zoom lens, 7 elements, 1 to 5.56 mm, f/1.8 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d11, d17
    1: (0.23, 1.82, 1.34, 0.955516),
    2: (1.97, 0.76, 1.05, 1.254488),
    3: (2.99, 0.14, 1.39, 0.910835),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.004286, -0.0008227, -0.0002982),
    4: (0.0, 0.003938, -0.000649, -2.587e-05),
    6: (0.0, -0.4106, 0.1751, -2.091),
    10: (0.0, -0.04226, -0.0002742, -0.00609),
    15: (0.0, 0.02237, -0.01619, -0.02158),
}  # fmt: skip


def rows(d4, d8, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (6.665, 0.139, 1.78472),  # 1
        (3.037, 0.107, None),
        (2.355, 0.731, 1.62299),
        (-7.748, d4, None),
        (-2.509, 0.086, 1.7432),  # 5
        (0.735, 0.312, None),
        (1.715, 0.247, 1.84666),
        (4.756, d8, None),
        (0.0, 0.1, None),
        (2.094, 0.301, 1.51633),  # 10
        (-5.088, d11, None),
        (2.314, 0.086, 1.84666),
        (1.123, 0.016, None),
        (1.176, 0.462, 1.60311),
        (-2.394, 0.537, None),  # 15
        (0.0, 0.645, 1.51633),
        (0.0, d17, None),  # 17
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
