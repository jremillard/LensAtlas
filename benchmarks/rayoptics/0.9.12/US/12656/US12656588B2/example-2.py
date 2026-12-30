"""Projection zoom lens, 15 elements, 22.48 to 46.74 mm, f/2.01 to 3.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d20, d25, d29
    1: (35.082, 23.209, 2.147, 10.19, 0.574, 0.8, 11.89048),
    2: (4.731, 1.0, 27.008, 7.027, 11.375, 20.651, 12.24166),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-13.991, 2.408311e-05, -3.401476e-08, 3.990211e-11, -2.973326e-14, 1.127176e-17, -3.750312e-23, -3.678011e-25, -1.974549e-27, 1.036649e-30),
    2: (-18.524, 2.403003e-05, -3.170813e-08, 3.111077e-11, -2.211033e-14, 2.002062e-17, -2.453815e-20, 1.596455e-23, -3.326071e-27, -2.942257e-31),
    16: (-0.87, -1.732947e-06, -1.07048e-07, 8.30142e-10, -8.001208e-12, 5.047189e-14, -1.367595e-16, -2.996037e-27, 0.0, 0.0),
    17: (-100.0, -9.54091e-06, 1.17986e-07, -9.03715e-10, 2.61689e-12, 6.99559e-15, -8.91007e-24, -3.09055e-27, -4.74894e-28, -1.80867e-23),
}  # fmt: skip


def rows(d6, d11, d13, d15, d20, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (-76.134, 2.713, 1.535),  # 1
        (-99.168, 1.2, None),
        (99.54, 2.5, 1.4875),
        (26.753, 15.676, None),
        (-85.935, 2.124, 1.4875),  # 5
        (68.773, d6, None),
        (-424.689, 5.174, 1.7552),
        (-111.974, 3.302, None),
        (54.303, 9.625, 1.762),
        (-56.127, 1.2, 1.7283),  # 10
        (2901.403, d11, None),
        (41.646, 4.508, 1.4388),
        (-296.89, d13, None),
        (-182.757, 1.2, 1.62),
        (34.852, d15, None),  # 15
        (-26.342, 1.4, 1.5831),
        (-80.0, 0.967, None),
        (107.415, 1.2, 1.7552),
        (51.383, 5.782, 1.497),
        (-27.871, d20, None),  # 20
        (-36.967, 1.258, 1.7174),
        (51.707, 7.033, 1.497),
        (-51.47, 0.5, None),
        (161.815, 7.601, 1.7552),
        (-49.074, d25, None),  # 25
        (869.776, 9.033, 1.497),
        (-71.607, 5.1, None),
        (0.0, 35.54, 1.5168),
        (0.0, d29, None),  # 29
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
print(json.dumps(out))
