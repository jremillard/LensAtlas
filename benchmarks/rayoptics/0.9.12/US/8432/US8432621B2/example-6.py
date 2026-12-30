"""Zoom lens, 15 elements, 14.211 to 147.070 mm, f/4.081 to 5.772. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.71  # no value depends on it

POSITIONS = {  # d6, d12, d15, d16, d21, d27
    1: (0.6, 3.191, 12.275, 6.1927, 4.954, 12.602),
    2: (21.169, 3.172, 6.8, 1.0657, 2.132, 33.936),
    3: (43.856, 6.006, 1.147, 0.7997, 1.479, 45.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (3194.054, 2.009e-05, -1.35328e-07, 4.88771e-10, 0.0),
    8: (-0.74, 4.53722e-05, 4.58905e-08, -4.75492e-10, 0.0),
    13: (0.0, 4.59445e-06, 0.0, 0.0, 0.0),
    17: (-1.71, 3.08157e-06, -1.09994e-06, 2.00617e-08, -3.16199e-10),
    18: (32.506, -1.49099e-06, -1.08239e-06, 1.71551e-08, -2.81766e-10),
    22: (2.753, -3.63208e-07, 1.08356e-07, 8.32948e-12, 2.88447e-12),
    23: (-0.727, 0.000104239, 2.3158e-07, 2.45927e-09, 1.86709e-11),
    24: (0.0, 1.5487e-06, -2.59516e-07, 0.0, 0.0),
    25: (0.0, 2.4761e-07, 2.8536e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d15, d16, d21, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (72.8298, 2.1, 1.8),  # 1
        (41.6724, 0.3, None),
        (41.4242, 6.0222, 1.497),
        (357.8105, 0.15, None),
        (49.0698, 5.8669, 1.618),  # 5
        (255.1984, d6, None),
        (-687.9791, 1.2, 1.8061),
        (13.0915, 5.49, None),
        (-41.8724, 0.9, 1.8061),
        (52.3232, 0.15, None),  # 10
        (24.7148, 3.424, 1.80518),
        (-34.7274, d12, None),
        (-16.8851, 0.8612, 1.63387),
        (-11.6934, 0.7499, 1.6968),
        (-1031.1238, d15, None),  # 15
        (0.0, d16, None),
        (23.6085, 2.533, 1.58913),
        (-368.9345, 0.15, None),
        (29.77, 3.6178, 1.618),
        (-21.8683, 0.9, 1.90366),  # 20
        (416.6196, d21, None),
        (23.6824, 9.0649, 1.497),
        (-26.1603, 5.38, None),
        (-34.7411, 3.9622, 1.53172),
        (-15.7371, 1.2, 1.883),  # 25
        (-151.7533, 3.1463, 1.69895),
        (-75.5582, d27, None),
        (0.0, 4.0, 1.51633),
        (0.0, 0.745, None),  # 29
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
out["ih_2"] = None  # this program cannot calculate it
out["ih_3"] = None  # this program cannot calculate it
print(json.dumps(out))
