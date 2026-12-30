"""Projection television lens with a thin correction lens, 6 lenses, f = 104.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10
    1: (36.4,),
    2: (35.55,),
    3: (37.3,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.326, -2.355e-07, -1.505e-10, 7.536e-14, -3.857e-17, 9.174e-21, -1.059e-24),
    2: (0.0, 1.469e-07, -1.695e-11, 3.153e-14, 5.873e-18, -7.355e-21, 1.92e-24),
    9: (0.0, 2.639e-07, 4.973e-10, -8.879e-14, 4.487e-17, -1.095e-20, -1.734e-24),
    10: (0.0, 8.827e-07, 4.826e-10, 6.637e-15, -8.763e-18, 2.104e-20, -6.838e-24),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (90.401, 17.0, 1.491),  # 1
        (551.71, 15.937, None),
        (-148.32, 6.0, 1.62),
        (100.99, 0.3, None),
        (102.822, 30.0, 1.517),  # 5
        (-134.365, 0.2, None),
        (85.085, 24.5, 1.517),
        (-309.659, 25.369, None),
        (-155.451, 9.0, 1.491),
        (-112.107, d10, None),  # 10
        (-57.391, 4.0, 1.62),
        (0.0, 3.285598, None),  # 12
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
