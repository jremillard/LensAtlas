"""Magnifying endoscope objective, 10 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d8, d10, d15, d18
    1: (9.7431, 0.1022, 1.1709, 0.4612, 0.6132),
    2: (2.7253, 0.9801, 0.293, 0.4612, 0.6132),
    3: (1.4649, 0.9801, 0.293, 0.0706, 1.0038),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-0.0017, -0.039683, 0.18236, -0.064698),
    12: (0.0001, -0.034127, 0.11702, -0.10082),
}  # fmt: skip


def rows(d8, d10, d15, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.2725, 1.883),  # 1
        (0.6916, 0.981, None),
        (4.3863, 0.2385, 1.83481),
        (0.8598, 0.6541, 1.48749),
        (-1.8, 0.6675, None),  # 5
        (5.2687, 0.4429, 1.48749),
        (-1.3362, 0.1703, None),
        (0.0, d8, None),
        (0.0, 0.2044, 1.883),
        (2.0063, d10, None),  # 10
        (1.3925, 0.6813, 1.43425),
        (26.1064, 0.0681, None),
        (1.6512, 0.8108, 1.6398),
        (-0.8347, 0.2385, 1.883),
        (2.3662, d15, None),  # 15
        (1.3748, 0.8926, 1.56907),
        (-1.4637, 0.2385, 1.84666),
        (0.0, d18, None),
        (0.0, 1.9077, 1.5592),
        (0.0, 0.0341, None),  # 20
        (0.0, 0.2044, 1.51633),
        (0.0, 0.0, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
