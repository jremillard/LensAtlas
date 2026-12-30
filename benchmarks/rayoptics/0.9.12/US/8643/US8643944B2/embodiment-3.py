"""Infrared zoom lens, 4 elements, 14.08 to 39.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 10600.0  # nm
STOP = 5
EPD = 0.7  # no value depends on it

POSITIONS = {  # d2, d4, d6, d8, d10
    1: (10.706, 31.224, 15.628, 1.411, 17.996),
    2: (28.286, 13.645, 15.623, 1.416, 17.996),
}

ASPHERES = {  # surface: K, A4, A6
    3: (75.4793, 2.32912e-05, 7.25919e-08),
    4: (-100.0033, 3.28211e-05, 3.72487e-08),
    5: (-11.9064, -8.83597e-06, -4.1101e-07),
    6: (-1.4566, -7.53352e-05, -1.59835e-07),
    8: (100.0658, 3.21451e-06, -8.01724e-09),
}  # fmt: skip


def rows(d2, d4, d6, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (81.0, 5.0, 4.0032),  # 1
        (146.8796, d2, None),
        (-116.9334, 2.0, 4.0032),
        (83.538, d4, None),
        (29.9322, 3.0, 4.0032),  # 5
        (35.9505, d6, None),
        (49.0, 3.0, 4.0032),
        (157.5165, d8, None),
        (0.0, 1.0, 4.0032),
        (0.0, d10, None),  # 10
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
