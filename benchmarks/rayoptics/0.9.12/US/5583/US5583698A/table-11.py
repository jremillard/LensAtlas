"""Zoom lens, 10 elements, 4.407 to 41.204 mm, f/1.856 to 2.329. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d20
    1: (0.4, 13.848, 4.829, 0.921, 1.999469),
    2: (9.23, 5.018, 1.846, 3.902, 1.999256),
    3: (12.0, 2.248, 4.505, 1.245, 1.998719),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.273356, -6.89093e-05, -3.04075e-05, -1.14272e-07, 1.71387e-08),
    12: (0.0, 0.000211932, -3.5612e-05, 2.39333e-07, 3.2246e-09),
    15: (-2.60011, -0.000163358, 7.9913e-06, -1.23352e-08, 1.02777e-09),
}  # fmt: skip


def rows(d5, d10, d12, d17, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (24.044, 0.9, 1.80518),  # 1
        (14.128, 4.8, 1.58913),
        (-74.619, 0.1, None),
        (13.166, 2.2, 1.60311),
        (20.021, d5, None),  # 5
        (11.618, 0.6, 1.7725),
        (4.728, 2.3, None),
        (-5.752, 0.7, 1.66547),
        (5.262, 2.0, 1.79925),
        (36.003, d10, None),  # 10
        (14.961, 1.65, 1.5145),
        (-58.877, d12, None),
        (-16.795, 0.6, 1.84666),
        (249.969, 1.9, 1.5145),
        (-9.593, 0.1, None),  # 15
        (16.805, 2.8, 1.48749),
        (-11.394, d17, None),
        (0.0, 12.0, 1.58913),
        (0.0, 3.7, 1.51633),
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
