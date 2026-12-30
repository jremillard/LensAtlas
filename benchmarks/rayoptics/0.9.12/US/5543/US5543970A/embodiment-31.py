"""Zoom lens, 6 elements, 9.25 to 52.5 mm, f/1.85 to 1.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d12, d14
    1: (36.975, 1.0, 15.0, 5.0, 13.02169),
    2: (17.857, 15.118, 11.453, 8.547, 13.02277),
    3: (1.1, 26.875, 13.198, 6.802, 13.02317),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -9.6729e-05, -5.341e-07, -7.8675e-09),
    10: (0.0, 1.1026e-05, 6.3211e-08, 2.1263e-09),
    12: (0.0, 8.5917e-05, 6.3785e-08, 8.3871e-09),
}  # fmt: skip


def rows(d4, d8, d9, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (33.393, 1.5, 1.84666),  # 1
        (23.0, 1.4, None),
        (24.437, 5.2, 1.713),
        (332.404, d4, None),
        (-269.129, 1.2, 1.7725),  # 5
        (8.231, 4.0, None),
        (41.906, 2.2, 1.84666),
        (-196.85, d8, None),
        (0.0, d9, None),
        (14.17, 1.5, 1.84666),  # 10
        (8.975, 7.3, 1.67),
        (-55.734, d12, None),
        (0.0, 5.0, 1.5168),
        (0.0, d14, None),  # 14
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
