"""Zoom lens, 8 elements, 6.61 to 31.69 mm, f/3.83 to 5.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d14, d16
    1: (1.12, 12.14, 5.12, 3.12),
    2: (7.07, 6.2, 8.73, 3.64),
    3: (12.08, 1.56, 14.2, 3.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.089, 0.000888562, -3.61869e-05, 7.8329e-07, -6.76838e-09),
    6: (-0.296, 0.000353825, 9.08035e-06, -3.61053e-06, 7.27912e-08),
    10: (-0.166, -0.000320762, 6.33467e-05, 7.37339e-07, 9.18568e-07),
    11: (0.0, 0.00110693, 8.64868e-05, 2.95171e-06, 1.47136e-06),
    15: (-1.49, 5.63156e-05, 4.10541e-06, -1.71153e-07, 3.86818e-09),
}  # fmt: skip


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (17.291, 0.8, 1.92286),  # 1
        (13.295, 0.32, None),
        (14.516, 3.0, 1.72916),
        (303.29, d4, None),
        (-21.32, 1.0, 1.80495),  # 5
        (4.685, 1.5, None),
        (7.818, 2.16, 1.92286),
        (17.094, d8, None),
        (0.0, 0.1, None),
        (5.201, 2.14, 1.58313),  # 10
        (-15.241, 0.1, None),
        (12.714, 1.41, 1.6968),
        (-12.714, 0.84, 1.68893),
        (4.262, d14, None),
        (12.25, 2.42, 1.52542),  # 15
        (-41.64, d16, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.49, None),  # 20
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
