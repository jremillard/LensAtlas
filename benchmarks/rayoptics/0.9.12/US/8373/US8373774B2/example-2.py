"""Zoom lens, 10 elements, 5.07 to 17.43 mm, f/3.57 to 5.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d12, d19, d21
    1: (0.5, 6.93, 7.68, 3.0, 4.47),
    2: (4.47, 2.96, 5.39, 5.51, 4.25),
    3: (6.59, 0.84, 1.16, 10.48, 3.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00027364, 1.4504e-06, -1.8043e-08, 1.0118e-11),
    5: (0.0, -0.0001661, -2.1998e-06, 3.7691e-08, 8.0754e-10),
    6: (0.0, 9.0942e-05, -2.7554e-06, 8.6822e-08, 2.9636e-10),
    13: (0.0, 0.00014635, 1.324e-06, 1.8472e-06, -1.6558e-08),
    14: (0.0, 0.00073575, 4.9561e-06, 2.2287e-06, 0.0),
    20: (0.0, -0.0011206, 0.0, 0.0, 0.0),
    21: (0.0, -0.0011206, 1.9313e-06, 1.1559e-06, -2.5715e-08),
}  # fmt: skip


def rows(d6, d11, d12, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (494.305, 0.8, 2.00069),  # 1
        (11.811, 2.81, None),
        (0.0, 9.0, 1.834),
        (0.0, 0.2, None),
        (9.368, 2.55, 1.713),  # 5
        (-40.214, d6, None),
        (-22.842, 0.7, 1.883),
        (14.261, 1.15, None),
        (-13.699, 0.7, 1.883),
        (20.441, 1.8, 1.92286),  # 10
        (-20.24, d11, None),
        (0.0, d12, None),
        (7.979, 1.95, 1.61772),
        (-66.841, 0.2, None),
        (15.96, 2.43, 1.497),  # 15
        (-18.074, 0.1, None),
        (10.141, 1.73, 1.48749),
        (60.508, 0.8, 1.92286),
        (4.794, d19, None),
        (20.078, 2.0, 1.497),  # 20
        (-32.393, d21, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 25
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
