"""Projection zoom lens, 14 elements, 14.2 to 21.1 mm, f/2.55 to 3.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.71  # no value depends on it

POSITIONS = {  # d6, d13, d15, d20, d27
    1: (6.49, 9.97, 8.35, 0.86, 32.098),
    2: (8.61, 3.78, 5.82, 1.39, 38.097),
    3: (8.85, 0.8, 1.68, 1.93, 44.375),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 8.4159e-05, -1.6258e-07, 2.396e-10, 1.0252e-15, -4.4487e-16, 5.6651e-19, -1.4016e-22),
    4: (0.0, 7.777e-05, -7.6149e-08, -1.2751e-10, 6.9122e-13, 8.7161e-16, -5.2808e-18, 5.9419e-21),
    26: (0.0, -2.7356e-06, 6.8176e-08, 1.1402e-10, 4.3531e-12, 0.0, 0.0, 0.0),
    27: (0.0, 2.2269e-05, 1.2531e-07, -7.9451e-10, 1.0073e-11, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d20, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (40.39, 2.0, 1.7552),  # 1
        (27.971, 6.92, None),
        (-37.277, 4.1, 1.53159),
        (-59.504, 5.64, None),
        (4914.482, 2.0, 1.84666),  # 5
        (29.546, d6, None),
        (56.614, 7.68, 1.74077),
        (-40.382, 1.27, None),
        (-46.097, 1.5, 1.497),
        (22.058, 5.99, None),  # 10
        (-57.021, 6.0, 1.64769),
        (-17.121, 1.8, 1.7725),
        (-94.921, d13, None),
        (90.549, 6.0, 1.72),
        (-155.491, d15, None),  # 15
        (31.526, 3.71, 1.713),
        (78.606, 10.5, None),
        (17.642, 4.96, 1.497),
        (-303.512, 0.3, None),
        (0.0, d20, None),  # 20
        (96.837, 1.5, 1.834),
        (10.749, 5.04, 1.48749),
        (-226.938, 2.79, None),
        (-15.477, 1.6, 1.8061),
        (-34.192, 0.3, None),  # 25
        (70.532, 4.72, 1.48749),
        (-17.501, d27, None),
        (0.0, 1.0, 1.5168),
        (0.0, 0.0, None),  # 29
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
