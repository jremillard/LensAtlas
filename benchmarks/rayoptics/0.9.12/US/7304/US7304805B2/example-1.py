"""Zoom lens, 19 elements, 17.56 to 82.5 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.88  # no value depends on it

POSITIONS = {  # d6, d14, d15, d21, d26, d32
    1: (1.89, 14.12, 3.33, 1.32, 9.28, 39.004622),
    2: (7.79, 10.94, 2.3, 3.45, 7.15, 42.221908),
    3: (29.18, 1.5, 2.83, 9.24, 1.36, 51.324769),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    28: (-0.254953, 4.80062e-06, -5.098044e-09, -1.819112e-11, -4.812577e-13),
}  # fmt: skip


def rows(d6, d14, d15, d21, d26, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (92.639, 1.4, 1.84666),  # 1
        (37.112, 1.64, 1.63555),
        (45.264, 6.36, 1.62299),
        (343.386, 0.12, None),
        (39.598, 5.72, 1.713),  # 5
        (158.97, d6, None),
        (97.473, 1.2, 1.7725),
        (10.269, 5.12, None),
        (-77.373, 1.0, 1.883),
        (29.599, 0.15, None),  # 10
        (16.673, 3.9, 1.80518),
        (-42.773, 0.35, None),
        (-29.375, 1.0, 1.67003),
        (36.835, d14, None),
        (0.0, d15, None),  # 15
        (53.824, 0.8, 1.713),
        (14.156, 3.31, 1.48749),
        (-40.833, 0.15, None),
        (23.252, 3.98, 1.48749),
        (-11.906, 0.9, 1.69895),  # 20
        (-18.332, d21, None),
        (-58.279, 2.12, 1.80518),
        (-16.947, 0.8, 1.744),
        (89.135, 4.85, None),
        (-19.882, 1.2, 1.60311),  # 25
        (-52.937, d26, None),
        (72.702, 6.67, 1.58313),
        (-21.391, 0.22, None),
        (-189.196, 4.69, 1.48749),
        (-19.544, 2.09, 1.63555),  # 30
        (-13.99, 1.3, 1.84666),
        (-38.794, d32, None),  # 32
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
