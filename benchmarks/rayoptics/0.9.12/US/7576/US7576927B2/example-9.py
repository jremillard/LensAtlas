"""Zoom lens, 7 elements, 6.6 to 31 mm, f/3.91 to 6.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d6, d12, d14
    1: (1.0, 15.04, 2.67, 4.86),
    2: (6.17, 7.53, 8.2, 5.7),
    3: (12.38, 1.08, 13.56, 7.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.98592e-05, 1.10983e-06, -1.38799e-08, 2.05789e-10),
    2: (0.0, -2.26413e-05, 2.33915e-06, -5.12737e-08, 6.21743e-10),
    3: (0.0, 0.000230269, -1.47119e-06, -3.88247e-08, 1.20634e-09),
    4: (0.0, -0.000323017, 9.43027e-06, -8.09017e-07, 1.22215e-08),
    8: (0.0, -0.00017049, -5.22036e-05, 1.35092e-05, -1.17412e-06),
    9: (0.0, 0.000522759, -5.11852e-05, 1.21991e-05, -9.50685e-07),
}  # fmt: skip


def rows(d2, d6, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (25.17, 2.87, 1.456),  # 1
        (-34.619, d2, None),
        (-17.761, 0.8, 1.8061),
        (6.479, 1.4, None),
        (11.066, 1.64, 1.92286),  # 5
        (30.143, d6, None),
        (0.0, 0.2, None),
        (5.96, 1.81, 1.64171),
        (-34.259, 0.12, None),
        (7.643, 1.9, 1.72916),  # 10
        (-43.828, 0.7, 1.84666),
        (3.808, d12, None),
        (24.046, 2.5, 1.70154),
        (-19.323, d14, None),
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
