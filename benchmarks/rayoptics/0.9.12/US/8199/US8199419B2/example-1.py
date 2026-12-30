"""Projection lens with variable focal length, 8 elements, 1 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d15, d19
    1: (1.316, 0.154, 0.108, 0.0005572647),
    2: (0.906, 0.338, 0.333, -0.0003985991),
    3: (1.316, 0.146, 0.116, -0.0007864821),
    4: (0.906, 0.326, 0.345, -0.001796819),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, -0.034851, 0.64538, 0.76153, -4.0697, 6.6351, -6.0944, 3.2512, -0.77827),
    2: (0.0, -0.032949, 0.90247, -0.93936, 1.9961, -3.8931, 2.7806, 0.59059, -1.0156),
}  # fmt: skip


def rows(d4, d9, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-5.433, 0.201, 1.5101),  # 1
        (8.778, 0.305, None),
        (0.0, 0.071, 1.4875),
        (1.111, d4, None),
        (2.526, 0.188, 1.7995),  # 5
        (-7.472, 0.38, None),
        (0.0, 1.216, None),
        (6.831, 0.144, 1.6968),
        (-1.996, d9, None),
        (-1.239, 0.054, 1.8467),  # 10
        (3.651, 0.095, None),
        (-1.537, 0.283, 1.623),
        (-1.321, 0.172, None),
        (10.008, 0.241, 1.6031),
        (-1.754, d15, None),  # 15
        (1.593, 0.228, 1.623),
        (8.939, 0.73, None),
        (0.0, 1.206, 1.5163),
        (0.0, d19, None),  # 19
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
