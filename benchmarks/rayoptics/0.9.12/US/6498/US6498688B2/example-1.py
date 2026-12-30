"""Zoom lens, 10 elements, 1 to 3.762 mm, f/2.64 to 5.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d17, d21
    1: (3.07158, 0.32105, 0.349977),
    2: (1.22258, 1.27394, 0.350154),
    3: (0.2707, 3.11948, 0.350759),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.04793, -0.0241273, 0.0483277, -0.0661716),
    19: (-58.8817, -0.0860311, 0.278699, -0.251478, 0.0),
}  # fmt: skip


def rows(d6, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (3.0112, 0.1578, 1.804),  # 1
        (1.178, 0.4126, None),
        (-6.1499, 0.1335, 1.804),
        (3.1539, 0.0485, None),
        (2.052, 0.2791, 1.84666),  # 5
        (11.35, d6, None),
        (0.0, 0.2184, None),
        (1.3621, 0.4612, 1.66547),
        (-1.3047, 0.1092, 1.834),
        (-2.9325, 0.0243, None),  # 10
        (1.178, 0.2913, 1.6516),
        (-11.4357, 0.1456, 1.801),
        (0.7642, 0.085, None),
        (1.7353, 0.2913, 1.801),
        (1.1012, 0.4248, None),  # 15
        (1.4143, 0.3034, 1.57501),
        (4.8747, d17, None),
        (15.7767, 0.2427, 1.60602),
        (-3.3516, 0.0485, None),
        (0.0, 0.3641, 1.5168),  # 20
        (0.0, d21, None),  # 21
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
