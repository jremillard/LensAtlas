"""Zoom lens, 10 elements, 1 to 2.827 mm, f/3.59 to 5.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d18, d19
    1: (1.57725, 0.0, 1.58862),
    2: (0.64592, 0.22951, 2.01389),
    3: (0.11482, 0.59928, 2.69835),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.8657, 0.15913, 0.2751, -0.38247, 0.16736),
}  # fmt: skip


def rows(d7, d18, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (2.89, 0.0777, 1.796681),  # 1
        (0.7334, 0.0015, 1.50625),
        (0.6206, 0.4275, None),
        (-8.2489, 0.0729, 1.716999),
        (2.8899, 0.0049, None),  # 5
        (1.4337, 0.1992, 1.79504),
        (28.1762, d7, None),
        (0.0, 0.0243, None),
        (1.2946, 0.136, 1.603001),
        (7.4007, 0.0049, None),  # 10
        (1.0102, 0.1457, 1.603001),
        (4.9871, 0.0049, None),
        (0.8152, 0.2089, 1.5168),
        (-2.7374, 0.1117, 1.834),
        (0.6125, 0.0777, None),  # 15
        (1.8649, 0.0583, 1.772789),
        (0.6291, 0.2307, 1.51823),
        (-1.5181, d18, None),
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
