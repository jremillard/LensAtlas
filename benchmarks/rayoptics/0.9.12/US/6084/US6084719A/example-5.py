"""Zoom projection lens, 10 elements, 24.33 to 25.77 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d22
    1: (4.57, 1.0, 25.880257),
    2: (1.1, 4.87, 25.729197),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.989225, 3.13527e-06, -8.99513e-10, 1.2318e-12, -7.66208e-16),
}  # fmt: skip


def rows(d7, d14, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (46.5, 3.0, 1.49377),  # 1
        (28.0, 10.31, None),
        (37.538, 3.0, 1.51793),
        (27.264, 10.07, None),
        (36.106, 3.0, 1.51793),  # 5
        (24.954, 38.04, None),
        (0.0, d7, None),
        (61.748, 5.33, 1.8125),
        (-5581.296, 16.25, None),
        (-52.0, 2.6, 1.80554),  # 10
        (71.667, 13.9, 1.62556),
        (-44.312, 0.1, None),
        (-1967.957, 7.23, 1.63722),
        (-75.054, d14, None),
        (85.543, 8.96, 1.7688),  # 15
        (-161.197, 4.87, None),
        (-57.59, 2.0, 1.8125),
        (380.827, 0.2, None),
        (59.5, 11.04, 1.69799),
        (-642.446, 3.0, None),  # 20
        (0.0, 4.9, 1.492),
        (0.0, d22, None),  # 22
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
