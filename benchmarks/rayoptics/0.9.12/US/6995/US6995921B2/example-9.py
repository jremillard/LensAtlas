"""Zoom lens, 9 elements, 5.97 to 14.07 mm, f/2.61 to 4.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d15, d17, d19
    1: (15.083, 4.341, 4.095, 1.000647),
    2: (6.475, 7.749, 4.671, 0.9999262),
    3: (1.929, 15.776, 2.898, 1.000155),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000365648, -7.69868e-06, 3.21673e-07, -1.69702e-08, 6.3951e-10, 3.39873e-12, -4.70104e-13, 5.69704e-15),
    9: (0.0, -0.000120418, 4.09247e-07, -1.17777e-07, 3.33202e-09, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.000134801, 2.11761e-05, -2.36142e-06, 1.08818e-07, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 2.73069e-06, 4.04193e-06, -1.57711e-07, 2.9591e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (32.532, 1.2, 1.7725),  # 1
        (8.982, 1.38, None),
        (15.418, 1.2, 1.7433),
        (6.71, 4.02, None),
        (13.742, 2.85, 1.69895),  # 5
        (-107.456, 1.0, 1.67003),
        (41.62, d7, None),
        (0.0, 1.0, None),
        (9.083, 1.87, 1.7725),
        (88.412, 1.8, None),  # 10
        (12.891, 1.45, 1.84666),
        (5.0, 2.57, 1.62041),
        (6.891, 0.41, None),
        (15.116, 1.63, 1.48749),
        (-27.872, d15, None),  # 15
        (21.495, 1.69, 1.713),
        (283.403, d17, None),
        (0.0, 1.43, 1.5168),
        (0.0, d19, None),  # 19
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
