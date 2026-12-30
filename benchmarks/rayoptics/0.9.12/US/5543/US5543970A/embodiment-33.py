"""Zoom lens, 10 elements, 6.68 to 50.4 mm, f/1.63 to 1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20, d22
    1: (26.305, 1.5, 8.4, 6.0, 5.745091),
    2: (13.663, 14.141, 5.911, 8.489, 5.746047),
    3: (1.0, 26.804, 8.912, 5.488, 5.745827),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 7.4769e-05, -1.0813e-06, 6.9175e-09),
    20: (0.0, 0.00045629, -8.0132e-07, 1.4697e-07),
}  # fmt: skip


def rows(d5, d11, d12, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (59.524, 1.7, 1.84666),  # 1
        (31.056, 5.1, 1.691),
        (310.019, 0.1, None),
        (30.78, 3.3, 1.691),
        (88.42, d5, None),  # 5
        (83.333, 1.0, 1.7725),
        (9.987, 3.5, None),
        (-26.407, 1.0, 1.7725),
        (13.369, 1.4, None),
        (17.739, 2.8, 1.7552),  # 10
        (-70.547, d11, None),
        (0.0, d12, None),
        (12.225, 4.6, 1.5168),
        (209.288, 0.1, None),
        (11.54, 3.4, 1.6425),  # 15
        (46.266, 0.5, None),
        (349.577, 1.4, 1.84666),
        (12.972, 1.4, None),
        (14.063, 2.1, 1.5168),
        (226.83, d20, None),  # 20
        (0.0, 4.0, 1.5168),
        (0.0, d22, None),  # 22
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
