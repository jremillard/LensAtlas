"""Zoom lens, 8 elements, 28.8 to 77.6 mm, f/3.59 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d16, d17
    1: (39.2667, 0.0, 43.5461),
    2: (13.2412, 6.0, 54.5125),
    3: (0.6663, 12.0, 70.601),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (27.7661, 4.945e-06, -2.0258e-09, 2.4886e-11, -1.7838e-14),
}  # fmt: skip


def rows(d7, d16, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (67.509, 1.7, 1.88067),  # 1
        (28.702, 6.0, None),
        (245.24, 0.03, 1.49521),
        (110.0, 1.7, 1.88067),
        (24.601, 3.49, None),  # 5
        (30.959, 6.5, 1.79504),
        (311.579, d7, None),
        (0.0, 0.0, None),
        (24.499, 3.75, 1.48749),
        (-371.259, 0.1, None),  # 10
        (20.26, 3.0, 1.62014),
        (73.132, 4.5, None),
        (-88.888, 3.4, 1.79504),
        (16.449, 1.2, None),
        (42.655, 3.5, 1.66446),  # 15
        (-39.623, d16, None),
        (0.0, d17, None),  # 17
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
