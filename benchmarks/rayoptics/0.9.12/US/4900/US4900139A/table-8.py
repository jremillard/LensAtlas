"""Projection television lens with a thin correction lens, 6 lenses, f = 96.87 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10
    1: (45.21,),
    2: (46.12,),
    3: (44.05,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.326, -2.013e-07, -4.457e-10, 3.147e-13, -1.513e-16, 3.487e-20, -2.575e-24),
    2: (0.0, 2.863e-07, -1.806e-10, 1.593e-13, 4.444e-17, -6.001e-20, 1.777e-23),
    9: (0.0, 9.194e-07, 9.549e-10, -2.721e-13, 1.107e-16, -4.843e-20, 5.51e-24),
    10: (0.0, 1.532e-06, 8.778e-10, 3.84e-15, -9.903e-17, 6.608e-20, -1.801e-23),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (79.527, 14.0, 1.491),  # 1
        (380.482, 14.45, None),
        (-116.43, 4.5, 1.62),
        (93.704, 0.1, None),
        (93.126, 31.0, 1.517),  # 5
        (-93.126, 0.2, None),
        (73.005, 20.0, 1.517),
        (-7708.286, 16.87, None),
        (-94.045, 8.0, 1.491),
        (-83.071, d10, None),  # 10
        (-53.241, 5.75, 1.62),
        (-130.0, 8.0, 1.435),
        (0.0, -5.49793, None),  # 13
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
