"""Zoom lens, 9 elements, 5.93 to 16.86 mm, f/2.8 to 4.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d15, d17, d19
    1: (20.29, 4.07, 4.205, 1.000353),
    2: (8.28, 9.24, 4.046, 0.999713),
    3: (1.52, 18.25, 3.131, 1.000117),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000232229, -6.31837e-06, 4.27101e-07, -2.21703e-08, 4.75981e-10, -6.35199e-13, -1.3656e-13, 1.51878e-15),
    8: (0.0, -0.000116901, -3.08214e-08, -6.84811e-08, 1.84472e-09, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, -4.24072e-05, 5.78346e-06, -2.30527e-07, 3.88547e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (27.153, 1.5, 1.7725),  # 1
        (8.488, 2.33, None),
        (29.611, 1.2, 1.7433),
        (8.616, 2.74, None),
        (15.215, 2.37, 1.71736),  # 5
        (274.175, d6, None),
        (0.0, 1.0, None),
        (9.107, 1.77, 1.8042),
        (57.756, 1.4, None),
        (10.88, 0.88, 1.82027),  # 10
        (5.494, 2.41, 1.48749),
        (16.048, 0.8, 1.84666),
        (7.345, 0.59, None),
        (29.391, 1.6, 1.7725),
        (-27.788, d15, None),  # 15
        (17.406, 1.88, 1.58913),
        (111.481, d17, None),
        (0.0, 1.98, 1.5168),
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
