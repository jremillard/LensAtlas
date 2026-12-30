"""Projection zoom lens, 15 elements, 22.48 to 54.4 mm, f/2.02 to 2.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d20, d25
    1: (34.97, 27.429, 2.637, 14.357, 1.0, 0.8),
    2: (3.712, 1.0, 29.424, 3.896, 15.0, 28.161),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-0.983, -2.878768e-05, 3.205886e-08, -2.237895e-11, 9.727985e-15, -3.702736e-18, -2.17133e-21, 2.479903e-24, 1.342193e-26, -1.597831e-29),
    4: (-0.884, -3.945656e-05, 3.96974e-08, -3.344213e-11, 1.038922e-14, -5.244096e-18, 1.550085e-20, 2.339581e-23, -6.338022e-26, 1.081227e-29),
    16: (1.01, -1.780601e-06, 3.916756e-10, 2.053676e-10, -5.221844e-12, 4.665867e-14, -1.367594e-16, 9.456911e-29, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d15, d20, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (66.254, 5.6, 1.61),  # 1
        (32.958, 2.178, None),
        (17.9, 3.0, 1.535),
        (13.819, 18.288, None),
        (-95.156, 2.0, 1.497),  # 5
        (79.901, d6, None),
        (189.148, 3.735, 1.7515),
        (-993.547, 0.8, None),
        (80.702, 10.271, 1.7685),
        (-52.087, 1.2, 1.7762),  # 10
        (-168.904, d11, None),
        (43.353, 7.073, 1.497),
        (-242.963, d13, None),
        (-54.571, 1.5, 1.5482),
        (39.536, d15, None),  # 15
        (-27.471, 1.4, 1.5831),
        (-37.612, 0.436, None),
        (1970.747, 1.2, 1.7395),
        (59.286, 5.937, 1.497),
        (-26.069, d20, None),  # 20
        (-37.518, 1.2, 1.7673),
        (50.454, 5.436, 1.497),
        (-117.153, 0.5, None),
        (153.15, 7.349, 1.7546),
        (-39.987, d25, None),  # 25
        (54.48, 5.807, 1.497),
        (-1037.188, 5.1, None),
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
