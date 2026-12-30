"""Zoom lens for a digital camera with plastic lenses, 6.3-18 mm, f/2.83-4.9, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (18.604, 4.366, 2.775, 1.074478),
    2: (6.886, 8.076, 3.106, 1.073634),
    3: (1.158, 16.37, 1.412, 1.072036),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00065827515, -1.9707352e-05, 2.7504984e-07, -1.8864547e-09),
    2: (0.0, 0.00052332489, -7.7608889e-06, -6.5727495e-07, 0.0),
    3: (0.0, 1.5198955e-05, 4.7645959e-06, -2.109283e-07, 0.0),
    10: (0.0, -0.00040606058, -5.054204e-05, -6.9204997e-06, 0.0),
    11: (0.0, 0.001767578, -6.9367389e-06, -1.0756071e-05, 0.0),
    12: (0.0, -0.00053378966, 4.0002221e-05, -1.5785796e-06, 0.0),
    13: (0.0, -0.00044715137, 6.0968912e-06, 1.1947368e-06, -7.4835983e-08),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-40.214, 1.8, 1.53048),  # 1
        (6.703, 3.5, None),
        (11.18, 2.4, 1.62017),
        (23.002, d4, None),
        (0.0, 1.0, None),  # 5
        (7.118, 3.5, 1.83481),
        (-12.681, 0.01, 1.514),
        (-12.681, 1.2, 1.80518),
        (8.691, 1.2, None),
        (5.234, 1.8, 1.53048),  # 10
        (6.338, d11, None),
        (19.777, 2.6, 1.53048),
        (-33.303, d13, None),
        (0.0, 1.0, 1.54426),
        (0.0, d15, None),  # 15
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
