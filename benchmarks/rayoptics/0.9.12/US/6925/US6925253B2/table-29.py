"""Zoom lens for a digital still camera, 5.298-15.93 mm, f/2.71-4.81, table 29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d14, d17, d19
    1: (18.812, 3.887, 1.0, 2.519391),
    2: (7.387, 8.784, 1.0, 2.518395),
    3: (0.8, 17.273, 1.0, 2.516387),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.337747, -2.55648e-05, -2.51707e-06, 1.26933e-07, -3.17465e-09),
    8: (-0.141801, -0.000119954, 3.34983e-06, -5.87463e-07, 2.64426e-08),
    13: (0.0, -0.000359554, -1.02563e-05, -1.19869e-06, 5.88132e-08),
}  # fmt: skip


def rows(d6, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (23.89, 1.2, 1.66549),  # 1
        (6.39, 2.477, None),
        (0.0, 1.15, 1.755),
        (18.112, 2.512, None),
        (15.39, 2.146, 1.74077),  # 5
        (62.385, d6, None),
        (0.0, 1.5, None),
        (7.999, 2.2, 1.66549),
        (0.0, 0.777, None),
        (10.599, 2.2, 1.6968),  # 10
        (78.018, 0.98, 1.80518),
        (5.699, 0.959, None),
        (24.202, 2.0, 1.60602),
        (-63.985, d14, None),
        (21.761, 1.9, 1.6968),  # 15
        (-20.418, 0.6, 1.69895),
        (-72.103, d17, None),
        (0.0, 2.22, 1.5168),
        (0.0, d19, None),  # 19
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
