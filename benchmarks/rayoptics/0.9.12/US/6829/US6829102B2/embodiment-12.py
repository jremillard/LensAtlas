"""Zoom lens, 9 elements, 5.98 to 16.89 mm, f/2.82 to 4.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d15, d17, d19
    1: (18.67, 4.39, 3.741, 0.9996463),
    2: (8.19, 10.26, 3.094, 0.9999133),
    3: (1.5, 18.59, 3.12, 0.9998862),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000351459, -8.1358e-06, 4.08027e-07, -2.24087e-08, 4.71948e-10, -8.86171e-13, -1.42043e-13, 1.59011e-15),
    8: (0.0, -7.63659e-05, 6.37036e-07, -1.16821e-07, 3.7407e-09, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.000100867, 2.91679e-07, -3.63439e-07, 9.13541e-09, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, -3.89759e-05, 5.94128e-06, -2.5975e-07, 4.43344e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (57.661, 1.2, 1.8042),  # 1
        (9.772, 1.42, None),
        (18.132, 1.2, 1.8061),
        (7.275, 2.98, None),
        (15.576, 2.55, 1.76182),  # 5
        (0.0, d6, None),
        (0.0, 1.0, None),
        (9.421, 1.76, 1.8061),
        (30.094, 0.66, None),
        (7.615, 1.26, 1.84666),  # 10
        (4.733, 2.6, 1.48749),
        (14.515, 0.8, 1.76182),
        (6.136, 0.47, None),
        (15.688, 1.62, 1.5168),
        (-26.089, d15, None),  # 15
        (17.208, 1.95, 1.58913),
        (639.864, d17, None),
        (0.0, 1.98, 1.5168),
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
