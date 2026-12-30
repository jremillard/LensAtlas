"""Zoom lens, 8 elements, 6.88 to 46.28 mm, f/3.3 to 5.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.34  # no value depends on it

POSITIONS = {  # d3, d7, d15, d17
    1: (0.86, 12.34, 2.15, 5.07),
    2: (7.53, 6.75, 8.73, 3.69),
    3: (13.7, 0.63, 15.24, 1.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.03379e-05, -5.30314e-08, 2.38853e-10, 0.0),
    4: (0.089, -4.93344e-05, 1.67517e-05, -1.98391e-07, 0.0),
    5: (-0.406, -0.000416293, 9.24712e-06, 4.77141e-07, 0.0),
    10: (-0.227, -0.000815716, -2.26164e-05, 0.0, 0.0),
    11: (0.0, 0.000646494, -3.54167e-05, 1.87547e-06, 0.0),
    16: (0.0, 0.000261106, -1.49917e-06, 6.34056e-07, -2e-08),
}  # fmt: skip


def rows(d3, d7, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (20.479, 0.8, 2.0017),  # 1
        (16.826, 4.06, 1.497),
        (-32.919, d3, None),
        (-11.994, 0.91, 1.83481),
        (6.532, 0.78, None),  # 5
        (8.849, 1.86, 1.92286),
        (21.254, d7, None),
        (0.0, 0.98, None),
        (0.0, -0.1, None),
        (5.038, 3.14, 1.497),  # 10
        (-11.062, 0.29, None),
        (5.13, 1.25, 1.60342),
        (8.213, 0.39, 2.0033),
        (3.497, 0.7, None),
        (0.0, d15, None),  # 15
        (22.108, 1.98, 1.7433),
        (-144.779, d17, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.37, None),  # 21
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
