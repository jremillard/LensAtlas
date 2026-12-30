"""Compact zoom with a diffractive surface, 39.35 to 126.13 mm, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (16.81796, 8.5),
    2: (6.71325, 40.53),
    3: (2.2, 86.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.000292522, -2.40451e-06, 2.37816e-08, -1.57985e-10, 1.33926e-13, 0.0),
    2: (0.0, -0.00030841, -2.14845e-06, 2.75231e-08, 2.47003e-10, -3.16403e-12, 0.0),
    3: (-0.00632241, -4.71686e-09, 3.4281e-10, -9.66991e-12, 1.06266e-13, 0.0, 0.0),
    7: (28.902, 4.34134e-05, 7.93558e-07, -5.85701e-08, 1.40223e-09, -1.40884e-11, 5.34936e-14),
    8: (0.0, -3.49699e-05, 1.98882e-06, -9.60916e-08, 1.83104e-09, -1.61211e-11, 5.48017e-14),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (19.23881, 2.5, 1.7495),  # 1
        (11.99789, 4.02698, None),
        (67.87361, 0.0, 1001.0),
        (67.87657, 4.09637, 1.51633),
        (-12.29798, 1.7, None),  # 5
        (0.0, d6, None),
        (-73.232, 3.2, 1.58144),
        (-26.11312, 4.23647, None),
        (-11.96875, 1.0, 1.72916),
        (-103.16767, d10, None),  # 10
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
