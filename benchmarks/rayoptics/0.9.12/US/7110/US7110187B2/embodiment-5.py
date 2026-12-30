"""Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.48 to 5.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (24.04, 4.11, 1.55, 1.002992),
    2: (5.65, 12.56, 4.0, 1.001386),
    3: (1.0, 28.29, 4.95, 1.00228),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.21, -0.00019181, 1.3698e-06, -1.4998e-07, 1.3783e-09),
    6: (-14.9562, 0.00050864, -2.0484e-05, 7.2324e-07, -3.2492e-08),
    7: (-0.1019, -0.0001193, -2.8075e-06, 1.5052e-07, -2.1677e-08),
    13: (0.0, -0.0010783, 0.00010681, -4.0356e-06, 6.9484e-08),
    14: (0.0, -0.0016528, 0.00016592, -6.3751e-06, 1.124e-07),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-162.9635, 1.1, 1.77377),  # 1
        (7.0981, 2.5, None),
        (12.7928, 2.3, 1.84666),
        (31.4308, d4, None),
        (0.0, 0.8, None),  # 5
        (14.3834, 1.9731, 1.58913),
        (-37.1198, 0.1, None),
        (8.1872, 3.4338, 1.6968),
        (-12.1414, 1.8, 1.801),
        (5.3637, 1.2, None),  # 10
        (12.2313, 2.6, 1.72916),
        (46.316, d12, None),
        (16.0438, 2.8931, 1.48749),
        (-413.3154, d14, None),
        (0.0, 0.95, 1.54771),  # 15
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, d18, None),  # 18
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
