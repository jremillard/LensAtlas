"""Vari-focal lens, 7 elements, 7 to 21 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.35  # no value depends on it

POSITIONS = {  # d5, d7, d10, d13
    1: (32.632, 0.6, 0.8, 17.15723),
    2: (16.134, 11.893, 6.004, 17.15784),
    3: (4.507, 12.94, 16.584, 17.15797),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 4.9237e-05, 5.1699e-07),
}  # fmt: skip


def rows(d5, d7, d10, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (14.3307, 1.0, 1.7725),  # 1
        (9.2878, 3.4, None),
        (22.3754, 3.6, 1.80518),
        (182.6498, 1.0, 1.7725),
        (9.6921, d5, None),  # 5
        (31.1842, 2.8, 1.60311),
        (-94.2051, d7, None),
        (32.2391, 1.0, 1.80518),
        (12.4066, 5.8, 1.6968),
        (-21.7625, d10, None),  # 10
        (0.0, 3.0, None),
        (-5.9364, 1.6, 1.49216),
        (-6.8832, d13, None),  # 13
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
