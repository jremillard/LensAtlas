"""Zoom lens, 15 elements, 9.76 to 170.8 mm, f/2.88 to 3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.49  # no value depends on it

POSITIONS = {  # d7, d15, d16, d22, d25
    1: (1.29, 67.56, 30.21, 1.5, 2.0),
    2: (57.68, 11.17, 6.08, 11.28, 16.34),
    3: (66.11, 2.75, 9.2, 14.39, 10.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (-5.92513, 5.82057e-05, -2.58588e-07, 1.27662e-09, -4.63061e-12, 7.89558e-15),
    18: (0.0, 5.44832e-06, 6.45439e-09, -4.15673e-11, 0.0, 0.0),
    23: (0.651718, -1.43082e-05, -2.07931e-08, 7.14543e-11, -2.32376e-13, 0.0),
}  # fmt: skip


def rows(d7, d15, d16, d22, d25):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (225.062, 2.5, 1.8061),  # 1
        (83.314, 9.84, 1.497),
        (-1696.509, 0.17, None),
        (100.848, 5.6, 1.497),
        (444.14, 0.17, None),  # 5
        (74.037, 6.64, 1.59522),
        (331.537, d7, None),
        (-2641.809, 1.6, 1.95375),
        (18.391, 6.78, None),
        (-52.009, 1.0, 1.76385),  # 10
        (256.413, 2.25, None),
        (-42.25, 1.0, 1.497),
        (361.017, 0.19, None),
        (59.047, 4.32, 1.95906),
        (-146.662, d15, None),  # 15
        (0.0, d16, None),
        (22.118, 5.32, 1.55332),
        (-65.869, 8.87, None),
        (95.356, 0.8, 1.8061),
        (20.322, 0.7, None),  # 20
        (28.952, 2.99, 1.497),
        (28.227, d22, None),
        (25.385, 6.9, 1.55332),
        (-18.924, 0.8, 1.8061),
        (-32.25, d25, None),  # 25
        (178.621, 0.8, 1.497),
        (21.462, 23.67, None),
        (23.998, 2.98, 1.497),
        (-2350.171, 2.99, None),
        (0.0, 3.5, 1.51633),  # 30
        (0.0, 2.02, None),  # 31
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
print(json.dumps(out))
