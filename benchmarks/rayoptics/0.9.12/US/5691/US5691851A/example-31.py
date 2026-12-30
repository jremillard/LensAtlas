"""Zoom lens, 11 elements, 28.8 to 101.92 mm, f/4.3 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d9, d15, d21
    1: (2.06, 11.63, 2.45, 8.24, 8.13585),
    2: (2.88, 7.42, 4.54, 3.4, 27.062594),
    3: (1.93, 1.23, 7.97, 0.72, 55.893151),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (4.43474, -0.000130628, -1.19449e-06, -1.10915e-08),
    14: (1.23309, 1.35869e-05, 3.45466e-07, 4.40662e-10),
}  # fmt: skip


def rows(d2, d5, d9, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-2676.553, 2.7, 1.620041),  # 1
        (-62.055, d2, None),
        (-32.412, 1.2, 1.772499),
        (35.498, 2.2, 1.84666),
        (233.581, d5, None),  # 5
        (18.701, 1.0, 1.84666),
        (12.635, 3.7, 1.48749),
        (-26.993, 0.8, None),
        (0.0, d9, None),
        (-24.318, 1.0, 1.805181),  # 10
        (-54.847, 0.33, None),
        (-27.761, 6.15, 1.568832),
        (-11.539, 0.3, None),
        (-20.096, 2.4, 1.583126),
        (-14.0, d15, None),  # 15
        (-32.265, 2.4, 1.84666),
        (-19.601, 0.3, None),
        (-38.07, 1.3, 1.804),
        (-549.177, 4.72, None),
        (-14.579, 1.5, 1.696797),  # 20
        (148.117, d21, None),  # 21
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
