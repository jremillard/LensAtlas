"""Zoom lens, 7 elements, 6.26 to 17.84 mm, f/2.88 to 5.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (15.27, 3.64, 0.49, 0.504163),
    2: (7.35, 2.34, 4.87, 0.520077),
    3: (2.34, 1.29, 11.55, 0.515919),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.00040355, -4.28609e-05, 1.76131e-06, -3.57512e-08, 3.82707e-10, -2.3254e-12, 9.28144e-15),
    2: (0.0, 0.000171896, -4.49118e-05, 2.78647e-07, 3.78293e-08, -5.34599e-10, -2.23641e-11, 2.16889e-13),
    7: (0.0, -0.000692098, -1.58003e-05, -7.7101e-06, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 0.000340368, -4.3629e-05, -6.64013e-06, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.000472582, 3.48734e-05, 1.296e-06, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (43.53, 0.72, 1.76802),  # 1
        (6.014, 2.52, None),
        (8.465, 1.65, 1.84666),
        (12.74, d4, None),
        (8.642, 1.2, 1.497),  # 5
        (108.053, 0.1, None),
        (4.408, 1.94, 1.497),
        (31.203, 0.81, None),
        (5.627, 0.4, 2.1312),
        (3.302, 2.7, None),  # 10
        (54.71, 1.36, 1.5927),
        (-7.874, d12, None),
        (-7.408, 0.8, 1.5247),
        (-32.229, d14, None),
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
