"""Camera lens, 5 elements, 38.04 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d10
    1: (1e10, 4.5, 23.933007),
    2: (336.06, 4.781, 28.691),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.6268e-05, -1.5704e-07, 3.7071e-10, -4.9536e-12),
    9: (0.0, -1.7724e-05, 9.0155e-08, -1.5695e-09, -1.828e-11),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (15.1755, 5.832, 1.816),  # 1
        (69.1339, 0.4, None),
        (36.0631, 1.165, 1.69895),
        (9.5797, d4, None),
        (0.0, 2.28, None),  # 5
        (38.4915, 4.539, 1.7725),
        (-10.2794, 0.978, 1.53256),
        (24.9835, 1.034, None),
        (102.4825, 1.587, 1.56907),
        (-160.6628, d10, None),  # 10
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
