"""Zoom lens, 5 elements, 23.18 to 65.14 mm, f/5.9 to 11.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (1.936, 8.848, 7.285083),
    2: (7.143, 3.642, 24.208777),
    3: (9.441, 1.343, 41.970836),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (0.0, -0.00064839576, -0.00022270957, 2.5428546e-05, -5.8437088e-06, 5.9325118e-07, 0.0, 0.0),
    7: (0.0, 0.0008206216, -0.00021306577, 7.583238e-06, 1.3493144e-06, -1.6414559e-07, 0.0, 0.0),
    10: (-2.6104, -0.0004308121, 7.9029598e-06, -3.6215925e-07, 2.4584758e-08, -8.8575696e-10, 1.4758413e-11, -9.1867045e-14),
    11: (0.0, -0.00034124342, 3.5900227e-06, 6.1282637e-08, -2.8544235e-09, 4.0215487e-11, -2.4978989e-13, 5.702073e-16),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-80.598, 0.95, 1.84666),  # 1
        (133.366, 0.1, None),
        (10.575, 1.997, 1.522),
        (44.062, d4, None),
        (0.0, 1.1, None),  # 5
        (46.512, 1.025, 1.522),
        (25.475, 1.417, None),
        (-10.0, 2.2, 1.6779),
        (-5.73, d9, None),
        (-11.959, 1.2, 1.522),  # 10
        (31.186, d11, None),  # 11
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
