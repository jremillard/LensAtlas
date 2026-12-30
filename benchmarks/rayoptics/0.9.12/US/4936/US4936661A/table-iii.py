"""Zoom lens, 5 elements, 28.9 to 77.69 mm, f/2.9 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (12.4, 4.4),
    2: (5.71, 23.1),
    3: (2.45, 47.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, 0.0001482, -4.078e-07, -3.0109e-09, 3.8939e-11, -8.7499e-13, 3.5204e-15),
    6: (0.0, -1.5875e-06, 6.0612e-07, -9.7661e-10, 4.9962e-11, -5.6869e-13, 5.7686e-15),
    7: (0.0, 6.0796e-05, 1.8751e-07, 4.496e-09, -7.7549e-12, -2.7249e-13, 2.6896e-15),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-15.629, 3.29, 1.8118),  # 1
        (-40.598, 0.16, None),
        (16.045, 5.83, 1.4891),
        (-20.437, 0.5, None),
        (-27.281, 3.73, 1.6425),  # 5
        (-17.169, d6, None),
        (-77.093, 5.47, 1.5705),
        (-44.998, 4.45, None),
        (-10.834, 1.22, 1.7762),
        (-49.535, d10, None),  # 10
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
