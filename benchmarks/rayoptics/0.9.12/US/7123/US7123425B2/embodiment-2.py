"""Zoom lens with a folding prism, 4.1 to 11.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d9, d10, d17, d19
    1: (1.0, 7.75, 7.26, 1.11, 1.67),
    2: (4.31, 4.44, 4.27, 4.77, 1.0),
    3: (7.75, 1.0, 1.0, 7.67, 1.37),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00031608, -6.1735e-07, -4.5767e-09),
    4: (0.0, -0.00020079, -9.311e-08, 1.0294e-08),
    6: (0.0, 0.00057738, 6.1928e-06, 3.8289e-07),
    7: (0.0, -0.00012116, 2.4022e-07, 1.1537e-06),
    11: (0.0, -0.00059238, -4.7973e-06, -2.0809e-07),
    15: (0.0, -0.00015057, 2.595e-06, 4.1292e-07),
}  # fmt: skip


def rows(d5, d9, d10, d17, d19):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (-10.02, 4.25, 1.8467),  # 1
        (0.0, 4.1, 1.8467),
        (0.0, 0.1, None),
        (23.56, 1.96, 1.7495),
        (-13.68, d5, None),  # 5
        (-7.8, 0.7, 1.744),
        (9.64, 1.1, None),
        (20.91, 1.13, 1.7552),
        (-18.83, d9, None),
        (0.0, d10, None),  # 10
        (7.84, 1.73, 1.4875),
        (-63.54, 1.08, None),
        (18.33, 1.8, 1.4875),
        (-12.12, 0.1, None),
        (15.54, 1.93, 1.6204),  # 15
        (-11.42, 2.71, 1.6989),
        (4.02, d17, None),
        (7.22, 1.62, 1.4875),
        (-20.57, d19, None),
        (0.0, 0.0, 1.6779),  # 20
        (0.0, 0.1, 1.5163),
        (0.0, 0.6, None),
        (0.0, 0.5, 1.5163),
        (0.0, 1.04, None),  # 24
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
