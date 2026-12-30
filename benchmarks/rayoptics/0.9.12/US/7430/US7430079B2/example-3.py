"""Zoom lens, 9 elements, 6.8 to 66.1 mm, f/2.9 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.34  # no value depends on it

POSITIONS = {  # d3, d9, d15, d17
    1: (0.5, 30.54, 5.74, 5.9),
    2: (16.23, 12.36, 7.82, 7.77),
    3: (21.83, 1.0, 26.8, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.89, -0.000243409, -9.55187e-06, 2.84768e-07, -1.66816e-08),
    12: (4.073, -4.71267e-05, -7.23416e-06, 1.62747e-07, -1.2123e-08),
    16: (1.512, -4.92552e-05, -1.74926e-06, -7.82319e-08, -1.02774e-09),
    17: (0.0, 0.000181227, 1.98411e-06, -3.04886e-07, 4.71106e-09),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (28.071, 1.0, 2.00069),  # 1
        (18.303, 5.9, 1.7432),
        (787.55, d3, None),
        (-354.88, 1.0, 1.883),
        (9.906, 3.8, None),  # 5
        (-19.516, 0.8, 1.883),
        (136.347, 0.1, None),
        (29.976, 2.5, 1.92286),
        (-40.507, d9, None),
        (0.0, 0.5, None),  # 10
        (12.136, 2.3, 1.497),
        (-25.267, 0.1, None),
        (8.094, 3.77, 1.7432),
        (9.619, 0.7, 2.0017),
        (5.417, d15, None),  # 15
        (11.63, 2.0, 1.53113),
        (89.127, d17, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.4, None),  # 21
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
