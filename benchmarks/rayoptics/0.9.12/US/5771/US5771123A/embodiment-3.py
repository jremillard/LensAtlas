"""Zoom lens, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d22, d25, d32
    1: (0.23, 6.88, 0.62, 2.52, 1.041524),
    2: (5.37, 1.74, 2.49, 0.65, 1.046627),
    3: (6.82, 0.3, 0.62, 2.52, 0.9991411),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.954257, 0.000308868, 4.12657e-05, -2.62894e-05, 0.0),
    25: (-8.04143, 0.00128861, -0.000889181, 0.0, 0.0),
    27: (-0.0213, 0.00490698, 0.000738385, 7.14546e-05, -3.33997e-05),
}  # fmt: skip


def rows(d6, d12, d22, d25, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (15.042, 0.32, 1.846659),  # 1
        (7.804, 0.05, None),
        (8.213, 1.05, 1.603112),
        (-47.054, 0.04, None),
        (6.163, 0.79, 1.603112),  # 5
        (20.829, d6, None),
        (11.83, 0.15, 1.882997),
        (1.644, 0.59, None),
        (-2.54, 0.15, 1.772499),
        (3.782, 0.21, None),  # 10
        (4.262, 0.44, 1.846659),
        (-9.296, d12, None),
        (0.0, 0.32, None),
        (23.655, 0.62, 1.6691),
        (-5.538, 0.25, None),  # 15
        (0.0, 0.2, 1.523),
        (0.0, 0.74, 1.4165),
        (0.0, 0.2, 1.523),
        (0.0, 0.69, None),
        (8.022, 0.89, 1.693501),  # 20
        (-2.408, 0.17, 1.846659),
        (-5.664, d22, None),
        (-3.002, 0.49, 1.846659),
        (-2.174, 0.17, 1.583126),
        (6.656, d25, None),  # 25
        (-9.673, 0.54, 1.583126),
        (-2.719, 0.05, None),
        (2.483, 0.15, 1.846659),
        (1.518, 1.01, 1.622992),
        (6.158, 0.49, None),  # 30
        (0.0, 0.91, 1.51633),
        (0.0, d32, None),  # 32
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
