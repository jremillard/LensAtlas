"""Zoom projection lens, 15 elements, 13 to 19.6 mm, f/2.56 to 3.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.65  # no value depends on it

POSITIONS = {  # d6, d13, d15, d20, d27, d29
    1: (7.4, 10.36, 8.16, 1.17, 0.3, 32.709518),
    2: (9.85, 0.88, 1.3, 2.51, 4.11, 41.360164),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 8.2637e-05, -1.7443e-07, 2.6784e-10, -4.4343e-14, -4.7993e-16, 8.2672e-19, -5.3601e-22),
    4: (0.0, 7.7646e-05, -8.9716e-08, -1.6957e-10, 7.8428e-13, 9.5429e-16, -6.3341e-18, 6.0698e-21),
    28: (0.0, -8.2792e-06, -3.5642e-08, 5.8201e-10, -7.3678e-13, -4.7993e-16, 8.2672e-19, -5.3601e-22),
}  # fmt: skip


def rows(d6, d13, d15, d20, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (49.449, 2.3, 1.834),  # 1
        (26.427, 6.56, None),
        (-53.376, 4.0, 1.53159),
        (-109.653, 4.05, None),
        (92.643, 2.0, 1.84066),  # 5
        (28.233, d6, None),
        (52.587, 7.13, 1.74077),
        (-49.285, 0.3, None),
        (-115.143, 1.5, 1.497),
        (18.863, 6.63, None),  # 10
        (-51.003, 5.78, 1.64769),
        (-17.507, 1.8, 1.7725),
        (-115.408, d13, None),
        (163.737, 5.96, 1.72),
        (-100.84, d15, None),  # 15
        (30.237, 3.55, 1.6935),
        (79.627, 11.09, None),
        (19.188, 4.45, 1.497),
        (-115.974, 0.36, None),
        (0.0, d20, None),  # 20
        (939.962, 1.5, 1.834),
        (11.33, 4.78, 1.48749),
        (-102.568, 2.71, None),
        (-14.396, 1.6, 1.8061),
        (-21.083, 0.3, None),  # 25
        (150.443, 4.13, 1.48749),
        (-20.138, d27, None),
        (-42.06487, 2.1, 1.5168),
        (-38.38528, d29, None),  # 29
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
print(json.dumps(out))
