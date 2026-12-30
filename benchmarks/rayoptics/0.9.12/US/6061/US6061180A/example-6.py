"""Zoom lens, 16 elements, 28.61 to 131.97 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d16, d19, d22, d28
    1: (2.5, 20.5, 1.0, 2.0, 9.0, 40.530727),
    2: (20.0, 10.53, 1.86, 5.75, 5.25, 49.652863),
    3: (37.5, 1.98, 2.96, 9.51, 1.49, 57.105804),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -5.80516e-06, -1.37535e-08, -1.64741e-10, 1.51766e-12),
    24: (0.0, 4.755e-07, 6.23518e-09, -6.87173e-11, 1.30172e-13),
}  # fmt: skip


def rows(d5, d13, d16, d19, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (181.129, 2.5, 1.84666),  # 1
        (69.891, 9.0, 1.6968),
        (-1273.718, 0.2, None),
        (51.589, 6.0, 1.713),
        (116.063, d5, None),  # 5
        (81.082, 1.2, 1.83481),
        (16.584, 7.2, None),
        (-66.656, 1.1, 1.804),
        (83.144, 0.2, None),
        (28.566, 5.5, 1.84666),  # 10
        (-46.46, 0.6, None),
        (-36.702, 1.1, 1.83481),
        (56.652, d13, None),
        (30.396, 1.0, 1.834),
        (18.492, 3.8, 1.58313),  # 15
        (-61.692, d16, None),
        (27.503, 3.9, 1.51742),
        (-22.583, 1.0, 1.84666),
        (-70.882, d19, None),
        (-35.318, 2.6, 1.84666),  # 20
        (-14.816, 1.0, 1.8061),
        (77.541, d22, None),
        (84.977, 6.2, 1.6968),
        (-25.721, 0.2, None),
        (72.612, 2.8, 1.60311),  # 25
        (-329.634, 4.4, None),
        (-20.431, 2.0, 1.84666),
        (-46.594, d28, None),  # 28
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
