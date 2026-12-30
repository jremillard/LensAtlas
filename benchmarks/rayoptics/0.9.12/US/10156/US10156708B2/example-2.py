"""Projection zoom lens, 9 elements, 16.9 to 20.28 mm, f/1.6 to 1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.84  # no value depends on it

POSITIONS = {  # d6, d16
    1: (9.527, 1.0),
    2: (5.02, 5.097),
    3: (1.263, 9.194),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.4265e-05, 2.0886e-08, -6.0231e-11, 0.0, 0.0),
    2: (-0.434, -1.7137e-05, -1.8297e-08, 5.2501e-11, -7.2535e-13, 0.0),
    10: (-4.9583, 0.0002173, -2.8668e-06, 1.3734e-08, -3.718e-11, 2.243e-13),
    11: (-11.3316, 0.00034203, -2.896e-06, 1.1572e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (22.577, 2.2, 1.53116),  # 1
        (14.075, 10.0, None),
        (-188.832, 1.5, 1.66998),
        (24.297, 9.635, None),
        (40.873, 3.0, 1.76182),  # 5
        (139.605, d6, None),
        (25.064, 4.2, 1.7859),
        (327.769, 10.0, None),
        (0.0, 5.284, None),
        (-11.402, 1.2, 1.83441),  # 10
        (-18.611, 1.649, None),
        (-19.682, 1.3, 1.74),
        (62.256, 5.2, 1.59522),
        (-21.779, 0.2, None),
        (146.817, 7.0, 1.497),  # 15
        (-19.569, d16, None),
        (35.463, 4.8, 1.62041),
        (984.815, 6.0, None),
        (0.0, 25.75, 1.5168),
        (0.0, 3.35, None),  # 20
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
