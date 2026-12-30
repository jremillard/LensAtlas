"""Zoom projection lens, 14.9 to 17.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.75  # no value depends on it

POSITIONS = {  # d7, d9, d11, d17
    1: (2.28, 10.54, 18.89, 0.55),
    2: (1.97, 1.7, 21.27, 7.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.681, 4.419e-06, -4.335e-08, 2.465e-10, -7.187e-13, 5.847e-16),
    17: (-0.2775, -2.809e-07, -6.822e-09, -4.69e-11, 5.243e-14, -5.34e-16),
}  # fmt: skip


def rows(d7, d9, d11, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (37.044, 1.65, 1.705),  # 1
        (19.103, 0.05, 1.526),
        (15.49907, 22.75, None),
        (-33.331, 1.5, 1.605),
        (42.393, 3.04, None),  # 5
        (115.344, 2.43, 1.766),
        (-1099.749, d7, None),
        (136.432, 3.14, 1.839),
        (-71.027, d9, None),
        (33.681, 3.53, 1.735),  # 10
        (1322.136, d11, None),
        (-25.827, 1.25, 1.826),
        (23.164, 6.7, 1.498),
        (-31.41, 0.15, None),
        (111.567, 6.1, 1.498),  # 15
        (-23.3034, 0.05, 1.526),
        (-24.67308, d17, None),
        (37.812, 4.46, 1.673),
        (-846.872, 5.0, None),
        (0.0, 29.2, 1.518),  # 20
        (0.0, 4.505871, None),  # 21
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
print(json.dumps(out))
