"""Zoom lens, 8 elements, 36.2 to 80 mm, f/3.4 to 6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (2.6, 10.423, 9.343216),
    2: (7.778, 4.869, 22.595265),
    3: (9.994, 1.111, 41.35142),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.2881, 6.9195e-05, -2.7604e-07, 5.2827e-10),
    2: (-6.0835, 0.00010663, -2.7495e-07, 1.7747e-10),
    4: (0.0165, 1.5923e-05, -9.5678e-08, 8.0081e-10),
    5: (2.826, -8.3774e-05, -1.0593e-07, 6.9582e-09),
    8: (5.1208, 8.362e-05, 3.802e-07, 2.5779e-08),
    9: (-0.0009, 1.0545e-05, -5.6033e-07, -1.3826e-09),
    10: (-1.72352, 2.2675e-05, -5.6816e-07, -2.086e-09),
    14: (0.0209, 2.708e-05, 3.165e-09, -1.3524e-10),
    16: (-0.43073, -1.1263e-05, 1.0319e-09, 4.8616e-10),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (64.927, 1.5, 1.76182),  # 1
        (29.945, 1.0, None),
        (14.478, 3.2, 1.5168),
        (156.72, d4, None),
        (-58.997, 1.093, 1.801),  # 5
        (18.024, 1.539, None),
        (49.385, 3.492, 1.71736),
        (-19.828, 3.795, None),
        (54.21, 1.695, 1.7985),
        (18.871, 1.492, None),  # 10
        (34.429, 3.974, 1.51728),
        (-13.173, 0.0, None),
        (0.0, d13, None),
        (-19.055, 2.699, 1.70055),
        (-16.375, 3.418, None),  # 15
        (-12.251, 1.799, 1.67),
        (-171.04, d17, None),  # 17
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
