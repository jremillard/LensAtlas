"""Zoom lens with an aspheric front lens, 35.7 to 68.6 mm, embodiment 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d21
    1: (51.091, 17.078, 38.270534),
    2: (26.932, 18.712, 48.609005),
    3: (13.46, 20.516, 59.353093),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.26, 3.644e-07, 5.873e-10, -9.242e-13, 1e-30),
}  # fmt: skip


def rows(d6, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (60.0, 1.5, 1.67025),  # 1
        (26.376, 10.0, None),
        (157.982, 5.0, 1.86074),
        (-169.173, 1.5, None),
        (-101.291, 1.8, 1.64),  # 5
        (91.01, d6, None),
        (40.317, 1.5, 1.75692),
        (18.766, 4.5, 1.58913),
        (-168.123, 3.0, None),
        (-390.738, 1.5, 1.79504),  # 10
        (54.969, 0.2, None),
        (27.489, 4.0, 1.80454),
        (-508.325, d13, None),
        (-432.862, 4.0, 1.59319),
        (-32.058, 1.0, None),  # 15
        (-19.259, 2.0, 1.74443),
        (45.99, 2.5, None),
        (-119.823, 2.5, 1.7481),
        (-60.302, 0.2, None),
        (81.507, 4.0, 1.7481),  # 20
        (-62.109, d21, None),  # 21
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
