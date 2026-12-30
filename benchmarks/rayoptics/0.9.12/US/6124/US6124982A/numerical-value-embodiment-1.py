"""Zoom lens, 24 elements, 5.5 to 46.75 mm, f/1.8 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = 0.27  # no value depends on it

POSITIONS = {  # d15, d23, d26, d47
    1: (0.56, 42.39, 1.0, 5.60756),
    2: (14.25, 26.25, 3.44, 5.617714),
    3: (21.71, 17.49, 4.75, 5.61097),
    4: (35.86, 5.95, 2.14, 5.608655),
    5: (36.71, 6.14, 1.1, 5.60931),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (449.9, 1.028e-06, -4.253e-10, 2.066e-13, -1.675e-16),
}  # fmt: skip


def rows(d15, d23, d26, d47):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (767.772, 2.5, 1.82017),  # 1
        (32.686, 19.47, None),
        (-78.489, 2.0, 1.82017),
        (136.127, 0.2, None),
        (88.252, 11.3, 1.76859),  # 5
        (-76.34, 1.24, None),
        (1861.454, 5.38, 1.49845),
        (-97.352, 10.1, None),
        (-658.162, 2.0, 1.81265),
        (44.836, 10.21, 1.49845),  # 10
        (-166.063, 0.2, None),
        (85.569, 10.07, 1.6052),
        (-71.853, 0.2, None),
        (45.705, 4.79, 1.73234),
        (94.082, d15, None),  # 15
        (36.489, 0.8, 1.88814),
        (14.884, 4.67, None),
        (-63.944, 0.8, 1.88814),
        (25.851, 2.8, None),
        (23.222, 5.03, 1.79191),  # 20
        (-26.612, 0.84, None),
        (-21.208, 0.8, 1.88814),
        (132.833, d23, None),
        (-27.903, 0.8, 1.77621),
        (64.341, 2.57, 1.85501),  # 25
        (-205.966, d26, None),
        (0.0, 1.2, None),
        (-340.189, 3.94, 1.50014),
        (-32.038, 0.15, None),
        (107.653, 3.72, 1.50349),  # 30
        (-60.918, 0.15, None),
        (45.74, 6.78, 1.50349),
        (-33.931, 1.2, 1.82017),
        (-384.229, 30.0, None),
        (56.736, 5.15, 1.51825),  # 35
        (-37.851, 0.15, None),
        (-68.7, 1.2, 1.88814),
        (21.283, 5.78, 1.51825),
        (-170.854, 0.15, None),
        (1021.831, 6.49, 1.55099),  # 40
        (-17.525, 1.2, 1.81265),
        (-60.667, 0.15, None),
        (60.452, 5.36, 1.65223),
        (-41.692, 5.0, None),
        (0.0, 30.0, 1.60718),  # 45
        (0.0, 16.2, 1.51825),
        (0.0, d47, None),  # 47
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
