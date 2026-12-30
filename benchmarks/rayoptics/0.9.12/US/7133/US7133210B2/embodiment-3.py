"""Viewfinder eyepiece with adjustable dioptres, 55.06 to 59.17 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d3, d5
    1: (18.0, 3.8, 1.7),
    2: (19.0, 3.0, 2.5),
    3: (21.0, 1.4, 4.1),
}

ASPHERES = {  # surface: K, A6, A8
    2: (1.9068, 0.0, 0.0),
    5: (-0.3724, -8.9327e-09, 9.49216e-11),
}  # fmt: skip


def rows(d1, d3, d5):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (-16.61312, 5.0, 1.49108),
        (-25.0, d3, None),
        (40.12, 6.5, 1.50871),
        (-18.3598, d5, None),  # 5
        (-65.0, 1.5, 1.84666),
        (133.93908, 2.0, None),
        (0.0, 72.227, 1.5168),
        (0.0, 4.0, None),  # 9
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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
