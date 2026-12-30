"""Zoom lens, 12 elements, 4.5 to 45 mm, f/1.84 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d26
    1: (0.39, 8.67, 1.96, 0.59, 1.200924),
    2: (7.12, 1.94, 0.47, 2.08, 1.167478),
    3: (8.65, 0.41, 1.89, 0.66, 1.146659),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.000454268, 2.93899e-05, -7.03576e-07, 1.38848e-07),
    12: (0.0, -0.00110746, 6.82738e-05, -6.98061e-06, 2.41862e-07),
    15: (0.0, 0.00013073, 0.000177048, -1.84182e-05, 1.01094e-06),
    18: (0.0, 0.00256301, -0.000343509, 7.26583e-05, -6.44093e-06),
}  # fmt: skip


def rows(d5, d10, d15, d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (23.926, 0.5, 1.84666),  # 1
        (12.577, 4.0, 1.757),
        (-334.526, 0.1, None),
        (11.644, 2.54, 1.497),
        (32.791, d5, None),  # 5
        (31.903, 0.5, 1.81474),
        (7.494, 1.47, None),
        (-5.462, 0.5, 1.883),
        (3.558, 1.27, 1.92286),
        (13.04, d10, None),  # 10
        (0.0, 0.1, None),
        (4.668, 2.55, 1.5168),
        (-14.653, 0.1, None),
        (-35.174, 0.5, 1.82027),
        (-57.035, d15, None),  # 15
        (4.325, 0.5, 1.69894),
        (2.466, 1.7, 1.58313),
        (-61.377, d18, None),
        (-14.24, 0.5, 1.8061),
        (3.772, 0.48, None),  # 20
        (0.0, 1.6, 1.5168),
        (0.0, 1.06, None),
        (5.84, 1.9, 1.6398),
        (-12.696, 0.1, None),
        (0.0, 2.25, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
