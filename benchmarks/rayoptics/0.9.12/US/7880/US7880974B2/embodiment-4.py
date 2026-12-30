"""Zoom lens, 6 elements, 3.71 to 14.1 mm, f/2.89 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.19  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (15.179, 4.014, 1.9),
    2: (5.27, 7.717, 2.374),
    3: (0.826, 16.597, 1.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000159884, -3.72197e-06, 7.91757e-08, -6.20424e-10),
    2: (-0.812109, -0.000281792, 5.87018e-05, -2.39167e-06, 4.42154e-08),
    3: (2.10615, -0.000655595, 2.96301e-05, -1.37344e-06, 6.73062e-09),
    4: (12.0906, -0.000478671, 2.28519e-05, -1.42379e-06, 1.259e-08),
    6: (0.0, -0.00187629, -0.000124179, 6.58784e-06, -1.88322e-06),
    7: (0.0, -0.000242967, -0.00017379, 2.38709e-05, -3.4637e-06),
    11: (0.0, 0.00175855, -0.000122088, 5.57392e-06, -1.26236e-07),
    12: (0.0, 0.00305623, -0.000177526, 6.43656e-06, -1.28821e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.005, 1.85135),  # 1
        (5.43, 2.422, None),
        (10.253, 2.073, 2.00178),
        (20.11, d4, None),
        (0.0, 0.0, None),  # 5
        (6.267, 2.107, 1.62263),
        (-10.967, 0.1, None),
        (12.578, 1.293, 1.883),
        (-6.283, 0.4, 1.69895),
        (3.745, d10, None),  # 10
        (17.651, 1.787, 1.61881),
        (-18.654, d12, None),
        (0.0, 0.3, 1.51872),
        (0.0, 0.72, None),
        (0.0, 0.5, 1.51872),  # 15
        (0.0, 0.6, None),  # 16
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
