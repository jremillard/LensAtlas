"""Zoom lens, 7 elements, 6.41996 to 18.48913 mm, f/1.8794 to 3.4414. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d9, d11, d13, d17
    1: (15.05021, 2.00138, 2.46286, 3.37105, 0.50001),
    2: (7.39373, 6.40192, 2.33064, 2.42127, 0.4999),
    3: (2.69994, 11.09864, 3.08616, 1.6455, 0.49994),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-2.5695, 0.0, 4.6879e-06, -5.0343e-08),
    3: (-11.8389, 0.000111, 4.8835e-06, -2.2353e-08),
    5: (-1.416, -0.00022154, 1.6991e-06, 0.0),
    6: (-63.5361, -0.00020102, 2.9251e-06, 0.0),
    9: (-0.1169, -0.002634, 0.00010018, -1.8484e-05),
    10: (0.0, -0.00038356, 7.5898e-06, 0.0),
    12: (0.0, -0.00031306, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-13.9027, 0.8, 1.497),  # 1
        (14.2424, 0.3849, 1.63494),
        (22.7579, d3, None),
        (0.0, 0.3, None),
        (8.454, 1.8463, 1.83481),  # 5
        (-19.5689, 0.0791, None),
        (6.5193, 1.7246, 1.883),
        (-3802.8463, 0.15, 1.83917),
        (3.3456, d9, None),
        (-30.3101, 0.5, 1.73077),  # 10
        (54.2118, d11, None),
        (85.0269, 1.3296, 1.883),
        (-9.6, d13, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, 1.51633),
        (0.0, d17, None),  # 17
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
