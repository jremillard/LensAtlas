"""Zoom lens, 12 elements, 4.7 to 87.77 mm, f/3.53 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22
    1: (0.93, 16.88, 8.71, 1.35),
    2: (21.74, 1.43, 10.88, 7.1),
    3: (22.36, 0.43, 24.61, 1.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (4741.45, -4.72041e-05, 5.42535e-06, -6.94159e-08, -9.97289e-10),
    7: (0.229998, -0.000112692, -4.94748e-07, 1.37221e-06, -2.97801e-08),
    15: (-0.34509, -0.000201393, 1.58506e-05, -1.9214e-07, 8.4703e-08),
    16: (-15.1399, 0.00014404, 3.12039e-05, -2.25001e-06, 2.17456e-07),
}  # fmt: skip


def rows(d5, d13, d19, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (47.703, 0.82, 1.85478),  # 1
        (24.829, 3.6, 1.497),
        (3256.582, 0.05, None),
        (24.063, 2.9, 1.7725),
        (100.673, d5, None),  # 5
        (399.368, 0.4, 1.85135),
        (6.096, 2.9, None),
        (-16.292, 0.3, 1.804),
        (0.0, 0.2, None),
        (17.024, 0.3, 1.804),  # 10
        (8.821, 0.17, None),
        (8.485, 1.4, 1.95906),
        (21.596, d13, None),
        (0.0, -0.2, None),
        (6.582, 1.6, 1.76802),  # 15
        (-28.693, 0.05, None),
        (6.2, 1.4, 1.713),
        (18.07, 0.3, 2.00069),
        (4.133, d19, None),
        (12.479, 2.6, 1.63854),  # 20
        (-11.039, 0.4, 1.85026),
        (-55.083, d22, None),
        (0.0, 0.8, 1.51633),
        (0.0, 0.78, None),  # 24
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
print(json.dumps(out))
