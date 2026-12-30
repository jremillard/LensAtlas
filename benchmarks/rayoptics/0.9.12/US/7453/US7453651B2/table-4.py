"""Zoom lens, 7 elements, 6.45 to 18.4 mm, f/2.88 to 5.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (17.1, 4.98, 0.63, 0.49717),
    2: (7.64, 4.53, 4.19, 0.50853),
    3: (2.14, 3.66, 10.62, 0.5352),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.000753079, -5.18867e-05, 1.99029e-06, -4.00566e-08, 3.59164e-10, -2.76419e-13, -1.00919e-14),
    2: (0.0, 0.000677286, -4.69717e-05, 1.81168e-07, 7.71077e-08, -2.60347e-09, 9.1877e-12, 3.63639e-13),
    7: (0.0, -0.000338376, 3.79659e-05, -7.70822e-06, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 0.000470401, 5.46777e-05, -1.02995e-05, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (72.507, 0.72, 1.8208),  # 1
        (6.505, 2.87, None),
        (9.515, 1.52, 1.9211),
        (15.05, d4, None),
        (8.796, 1.27, 1.51823),  # 5
        (-32.115, 0.2, None),
        (4.342, 1.38, 1.497),
        (8.547, 0.58, None),
        (6.356, 0.4, 2.0017),
        (3.816, 3.07, None),  # 10
        (-2288.032, 1.05, 1.5927),
        (-11.653, d12, None),
        (-8.22, 0.81, 1.5247),
        (-17.776, d14, None),
        (0.0, 0.64, 1.54892),  # 15
        (0.0, 0.64, None),
        (0.0, 0.64, 1.5168),
        (0.0, d18, None),  # 18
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
