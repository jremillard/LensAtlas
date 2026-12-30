"""Zoom lens, 13 elements, 5.18 to 49.5 mm, f/1.45 to 1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.26  # no value depends on it

POSITIONS = {  # d7, d12, d17, d25, d27
    1: (0.65, 29.24, 4.49, 0.0, 8.423832),
    2: (23.29, 6.6, 1.13, 3.36, 8.420084),
    3: (28.67, 1.22, 3.41, 1.08, 8.421662),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.019, -0.0001742168, -1.931318e-06, -7.238758e-09, -3.412288e-10),
    15: (0.001, -0.000151203, -1.528933e-06, -1.196156e-08, -9.4564e-11),
    24: (-0.032, -1.04334e-05, -6.251838e-07, 0.0, 0.0),
    25: (-0.017, -5.277589e-05, -1.097028e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d17, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (856.256, 1.35, 1.834),  # 1
        (33.873, 8.49, 1.43875),
        (-63.709, 0.12, None),
        (33.499, 5.0, 1.62041),
        (223.511, 0.2, None),  # 5
        (50.757, 2.78, 1.51742),
        (367.291, d7, None),
        (-476.376, 0.8, 1.834),
        (9.057, 3.42, None),
        (-22.812, 0.84, 1.51823),  # 10
        (10.79, 3.22, 1.84666),
        (62.554, d12, None),
        (0.0, 0.8, None),
        (52.976, 1.63, 1.6935),
        (682.019, 0.2, None),  # 15
        (23.771, 2.1, 1.51633),
        (61.861, d17, None),
        (15.273, 4.2, 1.497),
        (-51.085, 2.71, None),
        (-40.536, 0.99, 1.7552),  # 20
        (11.563, 0.99, None),
        (33.741, 2.41, 1.58913),
        (-19.009, 0.69, None),
        (14.48, 4.17, 1.5725),
        (-57.024, d25, None),  # 25
        (0.0, 4.0, 1.51633),
        (0.0, d27, None),  # 27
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
