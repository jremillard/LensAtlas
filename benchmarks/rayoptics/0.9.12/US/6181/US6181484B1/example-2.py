"""Zoom lens, 7 elements, 21.9 to 56.3 mm, f/5.1 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (6.2, 4.401181),
    2: (0.81, 33.33237),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.66841, -5.19751e-05, 4.1842e-06, 1.2019e-10, 5.92432e-11),
    4: (0.4008, 9.42627e-06, 6.48259e-06, 1.50816e-08, 6.08265e-10),
    8: (4.29571, 0.000130363, 8.02987e-07, -4.03351e-08, -5.55055e-10),
    9: (2.49034, 0.000735446, 5.06607e-07, -8.60922e-09, -1.48502e-09),
    10: (7.74971, 0.000489314, 4.32118e-07, -8.11576e-08, 1.5577e-10),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-10.708, 1.48, 1.84665),  # 1
        (-15.135, 0.1, None),
        (16.404, 2.37, 1.58913),
        (46.546, 2.97, None),
        (0.0, 1.79, 1.713),  # 5
        (-47.171, 0.1, None),
        (23.589, 2.6, 1.497),
        (-19.691, d8, None),
        (-13.589, 1.45, 1.49023),
        (-19.816, 0.1, None),  # 10
        (-148.331, 1.5, 1.80518),
        (-40.867, 3.22, None),
        (-7.363, 1.06, 1.8155),
        (-28.44, d14, None),  # 14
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
