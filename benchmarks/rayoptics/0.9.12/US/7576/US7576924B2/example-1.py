"""Zoom lens, 6 elements, 5.8 to 22.2 mm, f/2.86 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d11
    1: (16.73, 1.3),
    2: (6.51, 5.65),
    3: (1.5, 13.82),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00057759, 3.18741e-05, -8.21251e-07, 7.76919e-09),
    2: (0.0, -0.00105824, 2.36637e-05, -4.72993e-07, -1.5945e-08),
    6: (-0.289, -0.00013432, -1.32741e-05, 1.3864e-06, 0.0),
    9: (18.466, 0.00102416, 5.5505e-06, 1.49025e-06, 5.87865e-07),
    10: (-0.46, -0.0007456, -5.41084e-05, -1.49108e-07, -2.26247e-07),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-109.133, 0.7, 1.883),  # 1
        (6.005, 1.73, None),
        (11.191, 1.71, 1.84666),
        (54.513, d4, None),
        (0.0, 0.0, None),  # 5
        (4.493, 2.4, 1.51633),
        (9.235, 0.5, 1.90366),
        (3.829, 2.15, 1.62263),
        (-25.819, 6.73, None),
        (-3.83, 1.0, 1.497),  # 10
        (-6.033, d11, None),
        (0.0, 0.5, 1.53996),
        (0.0, 0.5, None),
        (0.0, 0.49, 1.51633),
        (0.0, 0.58, None),  # 15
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
print(json.dumps(out))
