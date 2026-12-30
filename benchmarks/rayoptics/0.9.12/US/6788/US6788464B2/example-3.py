"""Zoom lens, 15 elements, 28.93 to 101.46 mm, f/4.16 to 5.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d17, d22, d28
    1: (2.43, 15.1, 0.92, 9.23, 38.397876),
    2: (9.76, 7.5, 4.41, 5.74, 52.185601),
    3: (27.02, 0.86, 6.42, 3.73, 55.066279),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    24: (0.0, 7.03758e-06, 6.37933e-09, 7.45372e-11, 3.19869e-13),
}  # fmt: skip


def rows(d5, d13, d17, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (149.986, 1.5, 1.84666),  # 1
        (62.807, 6.75, 1.622992),
        (-687.901, 0.2, None),
        (40.254, 5.38, 1.712995),
        (113.21, d5, None),  # 5
        (120.661, 1.2, 1.834),
        (13.182, 4.93, None),
        (-60.749, 1.1, 1.804),
        (48.307, 0.16, None),
        (23.298, 3.35, 1.84666),  # 10
        (-63.551, 1.03, None),
        (-37.174, 1.0, 1.772499),
        (136.041, d13, None),
        (0.0, 0.39, None),
        (26.22, 1.0, 1.84666),  # 15
        (13.48, 4.09, 1.603112),
        (-49.033, d17, None),
        (26.427, 2.8, 1.749497),
        (50.82, 2.34, None),
        (-45.974, 2.47, 1.805181),  # 20
        (-13.593, 1.0, 1.72),
        (80.11, d22, None),
        (138.377, 4.0, 1.583126),
        (-31.298, 0.15, None),
        (79.528, 6.59, 1.518229),  # 25
        (-19.312, 0.97, None),
        (-18.204, 1.4, 1.805181),
        (-132.609, d28, None),  # 28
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
