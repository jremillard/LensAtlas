"""Compact zoom lens for 35 mm film, f = 39.1 to 87.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9
    1: (3.056, 14.288),
    2: (0.999, 9.179),
    3: (0.4, 7.931),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.877e-05, -1.303e-07, -7.509e-10, -2.246e-12, -7.946e-14, -5.693e-15),
    4: (0.0, -0.0001066, -4.836e-07, 2.081e-09, -6.14e-11, -1.798e-12, -2.293e-14),
    5: (0.0, -0.000179, -7.582e-07, -4.329e-09, -2.996e-11, -8.389e-13, -5.785e-14),
    8: (0.0, -2.344e-05, -1.263e-06, 6.102e-09, -3.576e-11, -6.482e-12, 8.306e-14),
    11: (0.0, 3.162e-07, 3.96e-07, -9.166e-09, 4.786e-11, 7.227e-13, -7.425e-15),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (43.603, 1.5, 1.59529),  # 1
        (25.305, 2.408, None),
        (-21.027, 1.3, 1.539),
        (37.822, d4, None),
        (14.122, 3.9, 1.49354),  # 5
        (-34.544, 0.149, None),
        (38.447, 3.4, 1.49354),
        (-44.39, 4.505, None),
        (0.0, d9, None),
        (-8.58, 1.93, 1.49354),  # 10
        (-14.985, 17.38371, None),  # 11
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["image_3"] = focus(lens)
print(json.dumps(out))
