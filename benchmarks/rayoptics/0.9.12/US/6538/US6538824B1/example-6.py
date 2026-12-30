"""Zoom lens, 7 elements, 4.51498 to 12.88808 mm, f/2.5879 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d14, d19
    1: (12.82458, 1.66703, 0.84088, 1.2088),
    2: (5.03634, 7.338, 0.59964, 1.2088),
    3: (2.0, 12.75814, 0.58685, 1.2088),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00022492, 1.2214e-06, 9.4346e-10),
    8: (0.0, -0.00065411, -2.8593e-05, -2.233e-06),
    12: (0.0, 0.00094936, 1.5574e-05, 7.8767e-10),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (300.0, 1.5565, 1.6935),  # 1
        (0.0, 0.2, None),
        (82.5564, 0.8, 1.7432),
        (5.1873, 1.4942, None),
        (6.3281, 2.268, 1.84666),  # 5
        (9.2079, d6, None),
        (0.0, 1.0, None),
        (4.0105, 2.5184, 1.8061),
        (-11.4735, 0.5, 1.76182),
        (3.0569, 0.9411, None),  # 10
        (5.5852, 1.5226, 1.6935),
        (21.9403, d12, None),
        (24.5302, 1.8257, 1.7859),
        (-17.1746, d14, None),
        (0.0, 0.8, 1.51633),  # 15
        (0.0, 1.5, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, d19, None),  # 19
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
