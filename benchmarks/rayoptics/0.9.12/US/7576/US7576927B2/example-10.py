"""Zoom lens, 7 elements, 6.6 to 31 mm, f/3.91 to 6.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d6, d12, d14
    1: (1.0, 15.03, 2.67, 4.81),
    2: (6.14, 7.51, 8.2, 5.62),
    3: (12.38, 1.08, 13.53, 7.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.75938e-05, 1.20753e-06, -1.46223e-08, 2.14106e-10),
    2: (0.0, -1.88727e-05, 2.57005e-06, -5.84582e-08, 7.23429e-10),
    3: (0.0, 0.000251042, -2.30552e-06, -1.30718e-08, 9.50618e-10),
    4: (0.0, -0.000287328, 7.95321e-06, -7.04413e-07, 1.02918e-08),
    8: (0.0, -0.000285331, -1.78138e-05, 5.74287e-06, -6.48494e-07),
    9: (0.0, 0.000401044, -6.65678e-07, 1.94321e-08, -4.40726e-08),
}  # fmt: skip


def rows(d2, d6, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (24.642, 2.9, 1.43875),  # 1
        (-33.135, d2, None),
        (-17.55, 0.8, 1.8061),
        (6.509, 1.4, None),
        (11.036, 1.65, 1.92286),  # 5
        (30.137, d6, None),
        (0.0, 0.19, None),
        (5.939, 1.82, 1.64005),
        (-30.831, 0.12, None),
        (7.767, 1.9, 1.72916),  # 10
        (-39.677, 0.7, 1.84666),
        (3.807, d12, None),
        (24.465, 2.5, 1.70154),
        (-19.399, d14, None),
        (0.0, 0.81, 1.54771),  # 15
        (0.0, 0.57, None),
        (0.0, 0.47, 1.51633),
        (0.0, 0.64, None),  # 18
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
