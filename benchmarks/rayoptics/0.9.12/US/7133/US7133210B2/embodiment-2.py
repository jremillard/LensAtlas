"""Viewfinder eyepiece with adjustable dioptres, 53.63 to 56.79 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d3, d5
    1: (18.5, 3.8, 1.7),
    2: (19.1, 3.0, 2.5),
    3: (21.5, 1.35, 4.15),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.1919, -1.2434e-06, -2.5478e-08, -9.6492e-11),
    5: (-0.4524, 4.017e-06, 1.7457e-08, -2.8072e-11),
}  # fmt: skip


def rows(d1, d3, d5):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (-15.25078, 5.0, 1.49108),
        (-26.73317, d3, None),
        (47.40778, 6.3, 1.67396),
        (-22.68702, d5, None),  # 5
        (-86.74734, 1.5, 1.84666),
        (86.74734, 2.0, None),
        (0.0, 71.114, 1.5168),
        (0.0, 4.3, None),  # 9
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
