"""Zoom lens, 13 elements, 4.01 to 46.53 mm, f/1.83 to 2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d9, d12, d17, d22
    1: (1.0, 5.2, 28.61, 16.08, 2.96),
    2: (15.0, 2.1, 17.61, 12.01, 6.33),
    3: (31.01, 2.1, 1.6, 4.74, 13.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.000491953, 6.79e-06, -1.28e-08, -6.61e-10),
    9: (0.0, -0.000709915, 7.88e-06, -6.18e-08, -6.52e-10),
    14: (0.0, -9.18e-05, 1.69e-09, 0.0, 0.0),
    15: (0.0, 7.15e-05, 0.0, 0.0, 0.0),
    23: (0.0, -0.000480905, 1.19e-05, 4.62e-08, 0.0),
    24: (0.0, -2.15e-05, 1.2e-05, 6.33e-08, 0.0),
}  # fmt: skip


def rows(d5, d9, d12, d17, d22):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (57.633, 1.1, 1.84666),  # 1
        (34.422, 9.5, 1.48749),
        (624.118, 0.15, None),
        (33.573, 5.4, 1.72916),
        (102.157, d5, None),  # 5
        (315.891, 1.1, 1.72916),
        (7.39, 4.29, None),
        (51.959, 1.1, 1.53368),
        (18.046, d9, None),
        (-15.144, 0.85, 1.618),  # 10
        (213.826, 2.2, 1.94595),
        (-29.905, d12, None),
        (0.0, 0.7, None),
        (12.96, 3.2, 1.53368),
        (-19.806, 0.15, None),  # 15
        (84.844, 0.7, 1.84666),
        (17.814, d17, None),
        (20.32, 3.4, 1.72342),
        (-33.647, 0.15, None),
        (16.079, 3.8, 1.58313),  # 20
        (-16.079, 0.7, 1.80518),
        (15.753, d22, None),
        (-92.156, 1.6, 1.53368),
        (-14.108, 2.7, None),
        (0.0, 1.0, 1.51633),  # 25
        (0.0, 0.3, None),
        (0.0, 0.7, 1.51633),
        (0.0, 0.5, None),  # 28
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
print(json.dumps(out))
