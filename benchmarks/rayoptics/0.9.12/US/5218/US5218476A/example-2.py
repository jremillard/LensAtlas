"""Zoom lens, 12 elements, 28.9 to 77.37 mm, f/4 to 8.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d22
    1: (3.1, 8.77, 8.13),
    2: (6.4, 4.29, 26.42),
    3: (10.27, 2.05, 48.75),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -3.0610322e-05, 1.730828e-08, 1.781947e-09),
    16: (0.0, 4.0322927e-05, 1.458405e-07, 7.6957961e-10),
}  # fmt: skip


def rows(d6, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-67.0, 1.5, 1.834),  # 1
        (44.499, 0.28, None),
        (53.147, 4.86, 1.6968),
        (-35.949, 0.1, None),
        (56.496, 1.79, 1.6968),  # 5
        (102.554, d6, None),
        (-18.376, 1.2, 1.83481),
        (15.85, 3.18, 1.80518),
        (-146.081, 0.59, None),
        (-88.965, 1.4, 1.49176),  # 10
        (-47.903, 0.48, None),
        (17.796, 6.7, 1.48749),
        (-10.202, 1.5, 1.80518),
        (-26.102, 0.49, None),
        (-1836.662, 2.2, 1.73077),  # 15
        (-17.51, d16, None),
        (-39.25, 2.37, 1.80518),
        (-18.754, 1.53, None),
        (-34.599, 1.3, 1.834),
        (105.749, 4.2, None),  # 20
        (-10.382, 1.4, 1.7725),
        (-33.09, d22, None),  # 22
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
