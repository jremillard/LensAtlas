"""Zoom lens, 15 elements, 7.5 to 86 mm, f/2.1 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d12, d22, d26, d30
    1: (1.0, 34.166, 1.0, 1.0, 2.026485),
    2: (56.319, 4.25, 3.613, 6.745, 2.044265),
    3: (60.499, 1.0, 1.086, 18.339, 2.063353),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -2.6006e-05, -1.2948e-08, -6.9799e-10),
    20: (0.0, 0.00039398, 3.3896e-06, 1.1071e-07),
    26: (0.0, -5.3134e-05, -5.9377e-07, 3.0506e-09),
}  # fmt: skip


def rows(d5, d12, d22, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (90.273, 1.2, 1.83304),  # 1
        (50.609, 6.584, 1.4931),
        (491.903, 0.1, None),
        (50.212, 5.97, 1.4931),
        (293.841, d5, None),  # 5
        (53.739, 0.8, 1.7545),
        (11.112, 7.57, None),
        (-105.475, 0.8, 1.76442),
        (16.958, 6.473, 1.77039),
        (-22.262, 0.563, None),  # 10
        (-19.229, 0.8, 1.84666),
        (-140.106, d12, None),
        (0.0, 0.8, None),
        (14.098, 2.18, 1.83255),
        (75.309, 4.215, None),  # 15
        (13.256, 3.141, 1.7107),
        (-15.268, 0.8, 1.80992),
        (7.879, 0.274, None),
        (7.0, 1.461, 1.5251),
        (13.82, 3.133, None),  # 20
        (21.375, 1.301, 1.7985),
        (2254.283, d22, None),
        (2109.616, 0.8, 1.64794),
        (9.838, 2.907, None),
        (21.069, 1.316, 1.7985),  # 25
        (59.731, d26, None),
        (21.61, 1.71, 1.84666),
        (97.515, 1.154, None),
        (0.0, 3.0, 1.5168),
        (0.0, d30, None),  # 30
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
