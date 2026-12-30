"""Camera lens, 8 elements, 18.3 mm, f/2.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.91  # no value depends on it

POSITIONS = {  # object distance, d9, d16
    1: (1e10, 5.44, 14.38),
    2: (200.0, 4.93, 15.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-4.6053, 0.0001969, -3.766e-06, 5.015e-08, -3.432e-10, 1.049e-12, 0.0, 0.0, 0.0),
    2: (0.1696, 0.0001384, -5.402e-06, 6.167e-08, -6.439e-10, 1.45e-12, 1.468e-13, -3.256e-15, 1.874e-17),
    16: (0.3774, 0.0001174, 3.79e-07, 5.5e-09, -8.152e-11, 4.137e-13, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (24.17, 1.1, 1.5163),  # 1
        (9.52, 4.7, None),
        (28.33, 1.7, 1.883),
        (86.37, 1.8, None),
        (-18.31, 0.9, 1.62),  # 5
        (23.0, 0.1, None),
        (21.57, 3.0, 1.883),
        (-33.72, 2.2, None),
        (0.0, d9, None),
        (20.85, 4.2, 1.883),  # 10
        (-11.73, 0.8, 1.6727),
        (27.0, 3.0, None),
        (-14.17, 0.8, 1.8467),
        (-88.0, 0.1, None),
        (70.4, 3.8, 1.8014),  # 15
        (-16.5, d16, None),
        (0.0, 2.5, 1.5168),
        (0.0, 0.466552, None),  # 18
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
print(json.dumps(out))
