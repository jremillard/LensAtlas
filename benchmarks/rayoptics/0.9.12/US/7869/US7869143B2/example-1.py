"""Camera lens, 8 elements, 5.99 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # object distance, d7, d13, d15
    1: (1e10, 4.19, 3.45, 5.37),
    2: (300.0, 4.03, 3.58, 5.4),
    3: (125.0, 3.84, 3.68, 5.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.82391, 8.44238e-05, -1.00402e-05, 2.96784e-07, -1.02358e-08),
    6: (0.0, 3.19453e-05, -1.90098e-06, 1.5952e-07, -4.45055e-09),
    14: (-26.92849, -1.76448e-05, -8.17352e-06, 6.90928e-08, -1.17272e-09),
}  # fmt: skip


def rows(d7, d13, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (35.082, 1.2, 1.43875),  # 1
        (6.7, 2.0, None),
        (11.715, 1.2, 1.51633),
        (5.0, 10.95, None),
        (17.371, 1.65, 1.6935),  # 5
        (-33.957, 3.81, None),
        (0.0, d7, None),
        (27.431, 2.24, 1.43875),
        (-9.0, 1.0, 1.71736),
        (-18.032, 0.2, None),  # 10
        (20.912, 1.0, 1.71736),
        (8.886, 2.34, 1.603),
        (-82.844, d13, None),
        (21.208, 1.25, 1.51633),
        (132.896, d15, None),  # 15
        (0.0, 1.24, 1.5),
        (0.0, 0.899901, None),  # 17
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
print(json.dumps(out))
