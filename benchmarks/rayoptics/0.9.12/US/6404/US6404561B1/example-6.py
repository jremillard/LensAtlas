"""Zoom lens, 11 elements, 5.3 to 50.1 mm, f/2.68 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d14, d18, d20
    1: (0.7, 26.404, 7.03, 1.341, 8.213529),
    2: (13.461, 13.643, 4.412, 3.96, 8.211738),
    3: (26.604, 0.5, 0.8, 7.572, 8.16975),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -3.092e-06, -1.5275e-06, 1.3017e-07, -3.6324e-09),
    10: (0.0, -9.2062e-05, -1.0571e-06, 4.0713e-08, -8.7049e-10),
    17: (0.0, 0.00030299, -1.3575e-05, -5.1291e-07, 1.6304e-08),
    18: (0.0, 0.0010542, 1.027e-05, -1.1812e-06, 5.9254e-08),
}  # fmt: skip


def rows(d5, d10, d14, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (52.184, 0.8, 1.84666),  # 1
        (31.633, 4.921, 1.4931),
        (737.681, 0.1, None),
        (29.287, 3.401, 1.7545),
        (76.097, d5, None),  # 5
        (67.989, 0.9, 1.7545),
        (6.835, 4.527, None),
        (-63.145, 0.8, 1.63854),
        (12.522, 2.492, 1.84666),
        (70.342, d10, None),  # 10
        (0.0, 1.0, None),
        (32.48, 2.226, 1.58267),
        (-14.911, 0.8, 1.84666),
        (-40.873, d14, None),
        (7.288, 6.052, 1.58267),  # 15
        (-14.17, 0.108, None),
        (-19.169, 1.201, 1.84666),
        (24.411, d18, None),
        (0.0, 3.0, 1.5168),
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
