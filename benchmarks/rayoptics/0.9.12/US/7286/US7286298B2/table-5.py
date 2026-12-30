"""Zoom lens, 11 elements, 8.12 to 53.51 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.41  # no value depends on it

POSITIONS = {  # d3, d10, d17, d19, d23
    1: (0.5, 24.551, 4.422, 5.91, 1.03961),
    2: (14.95, 11.112, 7.414, 7.571, 1.04692),
    3: (22.651, 2.2, 22.99, 4.533, 1.05057),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.6512e-06, 1.1771e-06, -2.4306e-08, 4.2017e-10),
    16: (0.0, -0.00026, -6.4175e-06, -3.3211e-07, -3.5479e-11),
    17: (0.0, 4.6e-05, 2.0409e-06, -2.1868e-07, -1.4e-08),
    18: (0.0, -0.00015542, -2.1955e-06, -1.895e-08, -1.2476e-09),
    19: (0.0, -0.00015762, -1.5046e-06, -7.0901e-08, -2.0136e-12),
}  # fmt: skip


def rows(d3, d10, d17, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (27.665, 1.2, 1.84666),  # 1
        (18.67, 4.93, 1.66672),
        (205.524, d3, None),
        (50.117, 1.0, 1.72916),
        (7.819, 4.22, None),  # 5
        (-39.138, 0.05, 1.50706),
        (-58.774, 0.8, 1.72916),
        (32.207, 0.2, None),
        (15.708, 1.85, 1.84666),
        (54.754, d10, None),  # 10
        (12.794, 1.52, 1.72916),
        (224.903, 0.2, None),
        (7.454, 2.37, 1.62299),
        (-87.546, 0.86, 1.69895),
        (6.145, 2.18, None),  # 15
        (12.707, 1.01, 1.525),
        (14.052, d17, None),
        (14.277, 1.81, 1.525),
        (255.275, d19, None),
        (0.0, 1.35, 1.5488),  # 20
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, d23, None),  # 23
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
