"""Projection zoom lens with an image inside, 18 elements, 4.43 to 4.53 mm, f/2.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25  # not given in the patent
EPD = 0.22  # no value depends on it

POSITIONS = {  # d10, d12, d14
    1: (1.915, 14.984, 24.548),
    2: (2.086, 14.073, 25.289),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.407593913, 0.006984922576, -0.0004013586781, -3.381453412e-06, 1.332296541e-06, -3.709376522e-08, -1.666832538e-09, 9.913840439e-11, 4.925745026e-13, -1.189288158e-13, 9.665214038e-16, 7.913238434e-17, -1.19333056e-18, -3.006399509e-20, 5.941720574e-22, 6.099456476e-24, -1.433388857e-25, -5.120106107e-28, 1.378132854e-29),
    2: (-4.656026123, 0.006555107615, -0.0004160832731, 7.690279972e-06, -6.511253427e-07, 1.133627009e-07, -6.109229498e-09, -3.306948571e-12, 1.172138491e-11, -2.832075226e-13, -8.634551076e-15, 3.872301101e-16, 3.169293744e-18, -3.120864042e-19, 2.045553568e-21, 7.671616585e-23, -3.672886353e-25, -2.43458586e-26, 2.573754902e-28),
    3: (-0.01171866, -0.001384552827, -1.895250907e-05, 9.382745492e-06, -6.770370208e-08, -2.662675634e-08, 3.899231224e-10, 4.199285761e-11, -7.700671366e-13, -4.019797891e-14, 8.119803563e-16, 2.384519365e-17, -5.005150476e-19, -8.542752275e-21, 1.807262885e-22, 1.689588246e-24, -3.543546631e-26, -1.414015044e-28, 2.914426163e-30),
    4: (-24.11110938, -0.002096906806, 0.0002177189817, 1.599466557e-06, -6.980126066e-07, 2.057608328e-08, 1.32109147e-09, -6.602569315e-11, -1.492690184e-12, 9.375711096e-14, 1.026049484e-15, -7.41307771e-17, -4.215051882e-19, 3.364759665e-20, 9.574801106e-23, -8.197833771e-24, -9.55339018e-27, 8.310589686e-28, 9.766628305e-32),
}  # fmt: skip


def rows(d10, d12, d14):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (-10.1848, 2.674, 1.53158),  # 1
        (-33.9096, 5.527, None),
        (34.9985, 2.849, 1.53158),
        (119.4115, 2.39, None),
        (25.358, 1.135, 1.90366),  # 5
        (13.6032, 6.181, None),
        (22.5643, 0.851, 1.8),
        (11.3714, 9.24, None),
        (-26.0416, 1.907, 1.6968),
        (23.174, d10, None),  # 10
        (67.8288, 7.866, 1.64769),
        (-28.7346, d12, None),
        (43.028, 8.292, 1.66672),
        (-43.3737, d14, None),
        (109.9613, 6.763, 1.6516),  # 15
        (-15.709, 2.018, 1.80518),
        (22.6406, 4.945, 1.497),
        (-25.9247, 1.362, None),
        (57.3307, 3.701, 1.7859),
        (-107.1132, 44.525, None),  # 20
        (48.1672, 5.781, 1.58313),
        (-68.6401, 48.175, None),
        (179.5776, 6.8, 1.5168),
        (-19.6451, 1.397, 1.72047),
        (-38.8077, 33.091, None),  # 25
        (-49.4705, 2.058, 1.85026),
        (38.5492, 4.618, 1.497),
        (-42.5481, 0.164, None),
        (48.8336, 4.56, 1.497),
        (-60.3899, 1.658, None),  # 30
        (57.6892, 2.417, 1.89286),
        (1495.6299, 12.751, None),
        (0.0, 49.915, 1.51633),
        (0.0, 0.0, None),  # 34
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
