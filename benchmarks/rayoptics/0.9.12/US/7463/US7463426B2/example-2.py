"""Zoom lens, 11 elements, 4.72 to 47 mm, f/2.83 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d12, d18, d20, d24
    1: (0.5, 20.35, 8.31, 0.05, 0.317361),
    2: (20.41, 6.37, 11.74, 4.76, 0.310974),
    3: (30.19, 0.53, 19.73, 2.21, 0.304867),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-2.24473, 0.000914803, 1.12793e-05, 4.60802e-07, 1.23365e-07),
    15: (79.6496, 0.000584958, 2.07949e-05, 3.35953e-07, 2.42783e-07),
    21: (-3714160.0, 0.000620063, -3.6536e-05, 2.12651e-06, -7.06009e-08),
    22: (-5.42295, -0.000267263, 1.60929e-05, -2.79043e-07, -2.2283e-08),
}  # fmt: skip


def rows(d5, d12, d18, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (38.973, 1.4, 1.84666),  # 1
        (30.798, 4.5, 1.48749),
        (122.673, 0.15, None),
        (51.633, 3.0, 1.48749),
        (-1754.434, d5, None),  # 5
        (90.693, 1.0, 1.883),
        (10.669, 4.0, None),
        (0.0, 16.0, 1.7725),
        (0.0, 1.72, None),
        (-22.899, 0.8, 1.883),  # 10
        (10.079, 2.51, 1.84666),
        (-67.22, d12, None),
        (0.0, 0.5, None),
        (6.982, 2.2, 1.6935),
        (-93.887, 0.12, None),  # 15
        (6.533, 1.7, 1.7),
        (-345.297, 0.5, 1.80518),
        (4.388, d18, None),
        (-4.814, 0.8, 1.5927),
        (-8.501, d20, None),  # 20
        (-329.8, 2.5, 1.73077),
        (-7.419, 1.5, None),
        (0.0, 1.2, 1.51633),
        (0.0, d24, None),  # 24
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
