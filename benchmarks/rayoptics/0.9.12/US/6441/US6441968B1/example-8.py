"""Zoom lens for a video camera, f = 3.629 to 33.966 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d10, d17, d19
    1: (0.5, 9.187, 5.093, 1.0),
    2: (6.82, 2.867, 1.866, 4.227),
    3: (8.886, 0.801, 5.093, 1.0),
}

ASPHERES = {  # surface: K, A4, A6
    8: (0.572706, 0.000618988, -7.79164e-05),
    12: (-0.904938, -0.000620804, 5.35921e-07),
    13: (-7.61315, -4.08628e-05, 4.08879e-07),
    18: (0.927471, -0.000645963, -3.45782e-05),
}  # fmt: skip


def rows(d5, d10, d17, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (32.817, 0.65, 1.80518),  # 1
        (13.418, 4.3, 1.60311),
        (-57.282, 0.15, None),
        (10.62, 2.25, 1.6968),
        (28.223, d5, None),  # 5
        (28.223, 0.5, 1.7725),
        (3.467, 1.75, None),
        (-4.893, 0.55, 1.66547),
        (4.405, 1.55, 1.80518),
        (0.0, d10, None),  # 10
        (0.0, 0.84, None),
        (6.489, 2.9, 1.60602),
        (-11.66, 0.1, None),
        (11.866, 1.4, 1.60602),
        (-14.736, 0.15, None),  # 15
        (-149.337, 0.5, 1.84666),
        (5.708, d17, None),
        (6.773, 2.0, 1.5145),
        (-62.784, d19, None),
        (0.0, 3.6, 1.51633),  # 20
        (0.0, 1.207249, None),  # 21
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
