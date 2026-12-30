"""Camera lens, 5 elements, 34.99 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d3, d9
    1: (1e10, 3.512, 22.724261),
    2: (310.02, 3.891, 27.106),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.8652e-05, -2.1199e-07, 4.6586e-10, -1.5993e-11),
    9: (0.0, 4.2343e-05, -7.5704e-07, 1.8309e-08, -7.132e-11),
}  # fmt: skip


def rows(d3, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (13.6671, 5.824, 1.7433),  # 1
        (67.7778, 1.001, 1.64769),
        (9.7893, d3, None),
        (0.0, 1.8, None),
        (23.6675, 3.931, 1.788),  # 5
        (-10.7243, 0.9, 1.56732),
        (19.3964, 0.941, None),
        (72.2365, 1.495, 1.56384),
        (-219.9894, d9, None),  # 9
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
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
