"""Zoom lens, 11 elements, 1 to 7.88 mm, f/1.85 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d16, d20
    1: (0.14, 2.29, 0.77, 0.44, 0.2049227),
    2: (1.43, 1.0, 0.34, 0.88, 0.1929472),
    3: (2.19, 0.24, 0.77, 0.44, 0.2095394),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.0461479, -0.00613609, -0.0051144),
    16: (0.0, 0.0595094, -0.0314558, -0.0160938),
    18: (0.0, -0.010003, 0.32828, -0.55815),
}  # fmt: skip


def rows(d5, d10, d13, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (7.4359, 0.1525, 1.84666),  # 1
        (2.5787, 0.6998, 1.51742),
        (-16.3638, 0.0254, None),
        (2.6694, 0.5305, 1.744),
        (22.3433, d5, None),  # 5
        (22.3901, 0.0847, 1.883),
        (0.8133, 0.3644, None),
        (-1.3274, 0.0847, 1.51742),
        (1.1738, 0.2966, 1.84666),
        (64.5759, d10, None),  # 10
        (0.0, 0.19, None),
        (1.47091, 0.6017, 1.58313),
        (-21.2964, d13, None),
        (1.7851, 0.0847, 1.84666),
        (0.8965, 0.6872, 1.58313),  # 15
        (-3.68405, d16, None),
        (-4.0195, 0.1017, 1.81474),
        (14.3067, 0.5085, None),
        (0.0, 0.8983, 1.51633),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
