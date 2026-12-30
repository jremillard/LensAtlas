"""Zoom lens, 8 elements, 6.78 to 32.88 mm, f/2.8 to 5.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.34  # no value depends on it

POSITIONS = {  # d3, d7, d13, d15
    1: (1.09, 12.84, 3.98, 1.98),
    2: (7.76, 5.62, 4.03, 4.71),
    3: (12.53, 0.7, 4.09, 9.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000577659, -1.40172e-05, 4.32513e-08, -1.4873e-08),
    9: (-0.041, -0.000430102, -4.52676e-06, -1.24567e-06, 0.0),
    10: (-33429.284, -3.36864e-06, 9.92967e-06, -2.26508e-06, 5.65164e-08),
    14: (-19.271, -0.0196367, 0.0016322, -0.000216157, 1.55737e-05),
    15: (160.263, -0.00602585, 0.000451098, -1.49008e-05, 5.22561e-07),
}  # fmt: skip


def rows(d3, d7, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (18.872, 0.86, 1.84666),  # 1
        (14.903, 2.46, 1.497),
        (-178.548, d3, None),
        (-18.365, 1.0, 1.8061),
        (5.839, 1.71, None),  # 5
        (11.404, 1.5, 1.92286),
        (40.773, d7, None),
        (0.0, 0.0, None),
        (5.455, 2.6, 1.497),
        (-379.928, 0.1, None),  # 10
        (5.299, 0.5, 2.00069),
        (3.532, 2.2, 1.56384),
        (13.169, d13, None),
        (-6.157, 1.0, 1.62238),
        (-57.851, d15, None),  # 15
        (0.0, 0.86, 1.53996),
        (0.0, 0.27, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 19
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
