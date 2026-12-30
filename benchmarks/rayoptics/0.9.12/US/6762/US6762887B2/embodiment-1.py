"""Zoom lens, 7 elements, 3.05 to 7.9 mm, f/0.98 to 1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 7
EPD = 0.15  # no value depends on it

POSITIONS = {  # d6, d7, d17
    1: (9.942, 7.54, 3.320646),
    2: (2.642, 4.289, 6.572595),
    3: (1.725, 0.624, 10.238254),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (1.3710183, -0.0003372856, 5.229652e-06, -4.895832e-07, 5.138015e-09),
    11: (-123.0702273, 3.418267e-05, 8.67364e-06, -4.641317e-07, 5.677795e-09),
}  # fmt: skip


def rows(d6, d7, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (17.735, 1.0, 1.83932),  # 1
        (5.948, 3.95, None),
        (-15.318, 0.8, 1.74678),
        (15.318, 0.75, None),
        (15.689, 2.92, 1.85504),  # 5
        (0.0, d6, None),
        (0.0, d7, None),
        (10.978, 4.9, 1.73234),
        (0.0, 0.53, None),
        (12.34, 2.66, 1.57486),  # 10
        (-32.792, 0.19, None),
        (-40.095, 0.86, 1.85504),
        (9.395, 0.56, None),
        (13.27, 4.03, 1.71615),
        (-13.27, 1.0, None),  # 15
        (0.0, 5.0, 1.51825),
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
