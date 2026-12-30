"""Zoom lens, 8 elements, 40.1 to 5.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (23.021, 1.4, 6.5, 1.7, 1.458438),
    2: (18.095, 6.326, 2.872, 5.328, 1.459021),
    3: (1.2, 23.221, 4.142, 4.058, 1.46116),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.00026043, 4.5238e-06, -1.1001e-07, 6.7972e-09),
    17: (0.0, 0.00047755, -2.2523e-08, 3.455e-07, -1.5381e-08),
}  # fmt: skip


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (23.421, 1.2, 1.8335),  # 1
        (15.69, 1.0, None),
        (17.075, 3.6, 1.7725),
        (613.828, d4, None),
        (-81.057, 1.0, 1.7725),  # 5
        (6.056, 2.4, None),
        (16.019, 1.9, 1.8335),
        (31.512, d8, None),
        (0.0, d9, None),
        (16.062, 2.7, 1.7725),  # 10
        (-43.357, 0.1, None),
        (9.345, 2.7, 1.713),
        (21.779, 0.8, None),
        (-51.114, 1.1, 1.8335),
        (12.093, 1.5, None),  # 15
        (-72.833, 3.0, 1.64),
        (-10.16, d17, None),
        (0.0, 4.84, 1.5168),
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
