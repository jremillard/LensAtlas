"""Zoom lens, 14 elements, 22.75 to 155.47 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d21, d27
    1: (1.3, 15.174, 4.45, 33.00185),
    2: (18.806, 7.64, 0.372, 52.10928),
    3: (33.718, 1.2, 0.7, 63.36229),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 1.3382026e-05, 9.8519488e-08, -2.0533289e-09, 1.4078856e-11, -2.8051717e-14),
    21: (0.0, 5.6033831e-05, 2.0859596e-07, -8.9435819e-10, -3.2902126e-11, 1.4244659e-12),
    24: (0.0, 2.4244833e-06, -1.8608783e-06, 6.5868793e-08, -1.535666e-09, 1.5529677e-11),
    25: (0.0, 5.2954566e-05, -1.5597732e-06, 5.6109687e-08, -1.3012153e-09, 1.394566e-11),
}  # fmt: skip


def rows(d6, d14, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (67.212, 0.85, 1.8335),  # 1
        (46.411, 0.01, 1.514),
        (46.411, 5.611, 1.60311),
        (-1533.625, 0.1, None),
        (37.479, 3.192, 1.4931),  # 5
        (80.254, d6, None),
        (55.942, 1.885, 1.76743),
        (11.445, 5.063, None),
        (-23.786, 0.85, 1.7545),
        (76.08, 0.1, None),  # 10
        (30.979, 2.383, 1.8335),
        (-51.984, 3.062, None),
        (-14.519, 0.85, 1.7545),
        (-33.01, d14, None),
        (0.0, 0.1, None),  # 15
        (18.695, 3.912, 1.51823),
        (-76.828, 0.117, None),
        (17.787, 5.364, 1.48749),
        (-191.752, 0.1, None),
        (-1380.472, 1.305, 1.84666),  # 20
        (22.105, d21, None),
        (13.823, 2.946, 1.51742),
        (-38.168, 0.1, None),
        (203.761, 0.85, 1.76743),
        (15.784, 5.907, None),  # 25
        (41.896, 1.417, 1.67339),
        (183.628, d27, None),  # 27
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
