"""Projection zoom lens, 15 elements, 22.48 to 46.74 mm, f/2.01 to 2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d20, d25
    1: (27.104, 18.022, 2.232, 18.021, 1.0, 0.8),
    2: (4.277, 1.0, 24.379, 4.057, 15.0, 18.347),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-2.48, -1.921889e-06, 2.74945e-09, -1.137669e-11, 2.742414e-14, -7.865071e-18, -3.322011e-20, 1.290167e-23, 5.703587e-26, -5.236582e-29),
    4: (-0.679, -1.496663e-05, 3.457696e-09, -8.074308e-12, 1.562949e-14, -9.657205e-18, 2.167155e-20, -7.022882e-23, 5.069303e-26, -5.523376e-30),
    16: (1.96, -1.179549e-07, 4.435432e-08, -1.173702e-10, -1.551758e-12, 4.665869e-14, -1.367594e-16, 3.154836e-27, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d15, d20, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (61.375, 5.5, 1.7373),  # 1
        (28.344, 14.135, None),
        (33.256, 5.5, 1.535),
        (27.343, 21.056, None),
        (-78.448, 2.0, 1.497),  # 5
        (57.525, d6, None),
        (177.383, 5.425, 1.795),
        (-106.272, 0.8, None),
        (59.425, 10.098, 1.795),
        (-61.544, 1.2, 1.7824),  # 10
        (1251.863, d11, None),
        (45.449, 6.698, 1.497),
        (-341.496, d13, None),
        (-115.03, 1.2, 1.795),
        (33.979, d15, None),  # 15
        (-23.85, 1.4, 1.5831),
        (-57.598, 0.532, None),
        (120.632, 1.2, 1.768),
        (43.186, 8.724, 1.497),
        (-22.039, d20, None),  # 20
        (-45.43, 1.2, 1.795),
        (49.551, 6.373, 1.497),
        (-131.779, 0.5, None),
        (157.946, 7.708, 1.795),
        (-49.81, d25, None),  # 25
        (101.434, 7.352, 1.497),
        (-79.439, 5.1, None),
        (0.0, 35.54, 1.5168),
        (0.0, 10.36, None),  # 29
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
