"""Zoom lens, 12 elements, 1 to 9.57 mm, f/1.85 to 2.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d20, d25
    1: (0.14, 3.71, 1.13, 0.436537),
    2: (2.63, 1.22, 0.53, 1.039235),
    3: (3.34, 0.51, 1.27, 0.29373),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.754631, -2.73688e-05, 0.0012451, -0.000165729, -0.0001574),
    18: (-3.39218, 0.00669863, 0.00173792, -0.00265527, 0.0010364),
}  # fmt: skip


def rows(d5, d12, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (10.249, 0.24, 1.84666),  # 1
        (4.638, 1.13, 1.603112),
        (-37.507, 0.04, None),
        (4.121, 0.67, 1.772499),
        (12.312, d5, None),  # 5
        (8.356, 0.14, 1.834807),
        (1.166, 0.59, None),
        (-2.383, 0.12, 1.804),
        (-16.695, 0.18, None),
        (2.654, 0.47, 1.84666),  # 10
        (-5.273, 0.12, 1.834807),
        (4.137, d12, None),
        (0.0, 0.3, None),
        (1.662, 0.57, 1.6935),
        (40.528, 0.36, None),  # 15
        (2.899, 0.14, 1.84666),
        (1.378, 0.48, None),
        (3.263, 0.36, 1.48749),
        (-21.73, 0.24, None),
        (0.0, d20, None),  # 20
        (2.224, 0.7, 1.696797),
        (-2.598, 0.12, 1.84666),
        (-35.66, 0.58, None),
        (0.0, 0.54, 1.51633),
        (0.0, d25, None),  # 25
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
