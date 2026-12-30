"""Zoom lens, 17 elements, 16.48 to 33.95 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d17, d22, d28, d30
    1: (28.899, 2.0, 7.082, 4.315, 18.070441),
    2: (9.423, 5.572, 3.51, 18.275, 18.065775),
    3: (0.5, 7.582, 1.5, 32.723, 18.063854),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.9244, -2.78471e-06, 3.86364e-09, -2.69774e-12, 9.05111e-16),
    2: (-0.8225, -2.58137e-06, 2.51888e-09, 2.34244e-12, 1.66721e-16),
    9: (0.0, -2.9735e-06, -1.01164e-09, 5.03482e-12, -6.96957e-15),
    21: (0.278, -2.19664e-07, -2.34247e-08, 1.80346e-10, -4.74051e-13),
    25: (0.0, 1.15418e-05, 5.82895e-09, -4.75474e-12, -1.24299e-13),
    29: (0.0, 1.07645e-05, -4.55699e-08, 1.3169e-10, -1.37085e-13),
    30: (0.0, 1.60203e-05, -5.49184e-08, 1.40358e-10, -1.3575e-13),
}  # fmt: skip


def rows(d8, d17, d22, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (73.22991, 2.0, 1.85135),  # 1
        (19.62926, 7.474, None),
        (61.15202, 2.0, 1.90043),
        (26.50584, 12.785, None),
        (-37.55896, 2.0, 1.49782),  # 5
        (312.9383, 0.15, None),
        (97.61558, 6.381, 2.001),
        (-90.94529, d8, None),
        (45.42754, 8.894, 1.58313),
        (-33.86178, 1.5, 1.6516),  # 10
        (-73.70296, 1.496, None),
        (108.06528, 1.5, 1.51742),
        (36.3259, 6.862, None),
        (27.56863, 1.5, 1.84416),
        (20.91099, 12.393, 1.48749),  # 15
        (-40.66843, 1.5, 1.80328),
        (-63.71042, d17, None),
        (0.0, 3.5, None),
        (-208.4906, 1.5, 1.744),
        (26.99771, 3.953, 1.80244),  # 20
        (62.64116, 1.0, None),
        (0.0, d22, None),
        (26.91271, 7.631, 1.49782),
        (-57.70103, 1.5, 1.88202),
        (-93.99278, 0.15, None),  # 25
        (62.42449, 1.5, 1.90043),
        (19.07512, 7.749, 1.49782),
        (83.0593, d28, None),
        (-135.0, 5.076, 1.7725),
        (-44.25074, d30, None),  # 30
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
