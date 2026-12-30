"""Zoom lens, 11 elements, 28.79 to 77.2 mm, f/3.3 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d18, d19, d23
    1: (34.0, 0.5, 1.5, 2.0, 37.88459),
    2: (11.86, 0.5, 7.77, 11.77, 37.92054),
    3: (1.27, 0.5, 18.04, 22.08, 37.97897),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 3.15e-05, 1.42e-07, 5.452e-10, 1.628e-11),
}  # fmt: skip


def rows(d8, d15, d18, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (91.78, 4.7, 1.51633),  # 1
        (19196.25, 0.2, None),
        (77.73, 1.5, 1.8061),
        (19.15, 9.5, None),
        (-117.62, 1.3, 1.62299),  # 5
        (53.44, 0.2, None),
        (30.49, 4.3, 1.76182),
        (101.37, d8, None),
        (17.82, 3.0, 1.6968),
        (36.69, 0.2, None),  # 10
        (18.53, 3.5, 1.834),
        (28.54, 1.3, None),
        (35.25, 1.2, 1.80518),
        (14.11, 3.5, None),
        (0.0, d15, None),  # 15
        (30.85, 1.0, 1.69895),
        (13.31, 4.0, 1.60562),
        (-101.25, d18, None),
        (0.0, d19, None),
        (-254.35, 1.3, 1.834),  # 20
        (45.73, 1.0, None),
        (56.22, 4.7, 1.57501),
        (-58.55, d23, None),  # 23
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
