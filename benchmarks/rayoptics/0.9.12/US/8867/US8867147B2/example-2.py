"""Wide-angle lens, 12 elements, 20.4 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d11
    1: (1e10, 11.67, 7.01),
    2: (583.06, 15.81, 2.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.499, -7.68272e-06, -1.86678e-08, -7.57497e-12, -1.46293e-13),
    4: (-1.5449, 2.20823e-05, 1.24878e-08, 1.05153e-10, -3.04569e-14),
    20: (-1.0, -1.10223e-05, -8.84178e-10, -7.31469e-12, 0.0),
}  # fmt: skip


def rows(d8, d11):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (58.184, 2.5, 1.6779),  # 1
        (15.5, 7.92, None),
        (36.85, 2.0, 1.741),
        (24.431, 9.97, None),
        (-45.723, 2.0, 1.49782),  # 5
        (64.259, 1.29, None),
        (58.335, 6.52, 1.8044),
        (-77.755, d8, None),
        (44.405, 1.0, 1.83481),
        (21.0, 8.44, 1.62374),  # 10
        (112.446, d11, None),
        (0.0, 1.1, None),
        (51.855, 7.86, 1.49782),
        (-55.109, 1.0, 1.77279),
        (337.63, 0.1, None),  # 15
        (40.646, 9.15, 1.49782),
        (-50.439, 4.1, None),
        (125.172, 5.52, 1.49782),
        (-52.959, 0.1, None),
        (-115.391, 1.0, 1.8061),  # 20
        (21.015, 9.19, 1.58913),
        (-72.261, 39.00484, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
