"""Optical disc objective with movable collimator, 3 elements, NA 0.606. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 650.0  # nm
STOP = 4
EPD = 0.25  # no value depends on it

POSITIONS = {  # d2, d6, d7
    1: (6.59, 2.301, 0.5),
    2: (5.71, 2.296, 0.6),
    3: (4.92, 2.28, 0.7),
    4: (1.37, 2.132, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    5: (-1.08974, 0.00288628, 3.16847e-06, -6.03541e-06, -5.03967e-07, -6.87062e-08, -6.17509e-09, -8.18994e-10, -2.01841e-10),
    6: (-23.5194, -0.000616199, -0.000132179, -2.76214e-05, -2.33274e-06, -1.20936e-07, 4.53476e-08, 1.49463e-08, -1.93636e-09),
}  # fmt: skip


def rows(d2, d6, d7):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (27.0, 2.0, 1.82793),  # 1
        (-85.707, d2, None),
        (-32.5, 1.5, 1.82793),
        (31.124, 5.0, None),
        (2.8, 3.3, 1.49936),  # 5
        (-6.913, d6, None),
        (0.0, d7, 1.57747),
        (0.0, 0.0, None),  # 8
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
