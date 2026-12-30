"""Zoom lens, 5 elements, 2.808 to 5.377 mm, f/2.81 to 5.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.14  # no value depends on it

POSITIONS = {  # d2, d4, d6, d11
    1: (10.0068, 1.05, 1.275, 0.252859),
    2: (7.4139, 2.3205, 2.5974, 0.252833),
    3: (5.4033, 1.9779, 4.9506, 0.253217),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.906725, 0.0033203, 0.00035547, 1.1938e-08, 1.2e-13),
    4: (-6.91576, -0.00039728, 0.00011265, 1.8674e-08, 2.4461e-14),
    6: (-18.81706, 0.0076123, 1.516e-05, -3.2824e-07, -1.553e-10),
}  # fmt: skip


def rows(d2, d4, d6, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (13.361, 1.1, 1.49023),  # 1
        (2.2525, d2, None),
        (5.0223, 2.25, 1.49023),
        (-36.6484, d4, None),
        (4.7555, 1.65, 1.49023),  # 5
        (8.9267, d6, None),
        (15.9766, 3.0, 1.7725),
        (-3.0277, 1.0, 1.84666),
        (-22.9313, 2.0, None),
        (0.0, 0.55, 1.51633),  # 10
        (0.0, d11, None),  # 11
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
