"""Zoom lens, 7 elements, 6.95 to 19.82 mm, f/2.8 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.35  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (16.0, 5.41, 1.71, 1.458558),
    2: (8.01, 6.92, 5.37, 1.471028),
    3: (1.53, 4.53, 15.52, 1.49756),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000229038, -7.36924e-06, 2.34103e-07, -8.93361e-09),
    6: (0.0, 6.05876e-05, 1.21497e-05, -6.68719e-08, 0.0),
    7: (0.0, 0.000159111, 1.1364e-05, 0.0, 0.0),
    13: (0.0, -0.000272178, 1.70604e-05, -8.01931e-07, 1.40239e-08),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (71.517, 1.5, 1.8061),  # 1
        (6.546, 2.39, None),
        (10.472, 1.61, 1.92286),
        (17.375, d4, None),
        (0.0, 0.8, None),  # 5
        (11.023, 1.73, 1.583126),
        (-19.937, 0.23, None),
        (5.608, 2.45, 1.643507),
        (-17.615, 0.91, 1.84666),
        (4.458, d10, None),  # 10
        (18.804, 1.49, 1.527082),
        (-96.678, d12, None),
        (17.357, 1.66, 1.72727),
        (94.511, 0.75, None),
        (0.0, 3.42, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
