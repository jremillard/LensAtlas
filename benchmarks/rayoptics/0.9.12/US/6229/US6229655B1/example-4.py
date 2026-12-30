"""Zoom lens, 6 elements, 5.4 to 10.5 mm, f/2.9 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (15.765, 1.0, 4.503278),
    2: (7.542, 2.668, 4.503883),
    3: (1.5, 5.052, 4.503891),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 9.0348e-05, 1.3458e-06, 1.4476e-07, 0.0),
    6: (0.0, -0.00032219, -2.5483e-06, -8.6784e-08, 0.0),
    11: (0.0, 0.0020489, 2.7321e-05, 4.0971e-06, -2.0451e-07),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (13.912, 1.5, 1.7545),  # 1
        (6.626, 2.111, None),
        (25.35, 1.0, 1.7545),
        (7.001, 0.893, None),
        (14.283, 4.843, 1.5834),  # 5
        (-45.283, d6, None),
        (0.0, 1.5, None),
        (5.964, 4.216, 1.65656),
        (-7.373, 0.208, None),
        (-6.131, 1.3, 1.5834),  # 10
        (9.768, 2.852, None),
        (-77.516, 1.708, 1.522),
        (-8.818, d13, None),
        (0.0, 3.4, 1.54426),
        (0.0, d15, None),  # 15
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
