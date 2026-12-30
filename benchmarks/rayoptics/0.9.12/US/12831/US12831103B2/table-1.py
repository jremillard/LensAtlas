"""Zoom lens, 14 elements, 20.61 to 38.72 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11, d15, d18, d25
    1: (21.33, 6.72, 4.29, 9.91, 31.47675),
    2: (7.98, 11.43, 12.93, 5.21, 36.18528),
    3: (3.07, 7.7, 21.57, 1.08, 40.33304),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -2.12988e-07, -1.38481e-09, -2.96618e-12, 0.0, 0.0),
    14: (0.0, 2.70462e-08, 5.91799e-10, 6.68411e-12, 0.0, 0.0),
    16: (0.0, -6.84993e-07, -1.21471e-08, -2.80284e-11, 0.0, 0.0),
    24: (0.0, -3.85359e-05, 1.24853e-07, -2.07298e-10, 0.0, 0.0),
    25: (-9.43177, 3.6216e-05, -1.1477e-07, 1.047e-09, -3.4597e-12, 2.70504e-15),
}  # fmt: skip


def rows(d7, d11, d15, d18, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (50.138, 1.5, 2.001),  # 1
        (22.57, 7.45, None),
        (116.355, 1.3, 1.59282),
        (35.489, 4.98, None),
        (-173.357, 1.2, 1.497),  # 5
        (27.379, 5.78, 1.91082),
        (103.647, d7, None),
        (-67.008, 1.0, 1.85478),
        (55.824, 0.36, None),
        (64.927, 4.72, 1.95375),  # 10
        (-46.353, d11, None),
        (30.945, 1.0, 1.90366),
        (22.207, 6.69, 1.59522),
        (-195.735, 1.37, None),
        (0.0, d15, None),  # 15
        (-31.517, 0.8, 1.6134),
        (27.386, 2.64, 1.92286),
        (80.449, d18, None),
        (30.011, 5.74, 1.497),
        (-31.783, 0.45, None),  # 20
        (44.726, 6.67, 1.497),
        (-20.853, 0.8, 2.0509),
        (-44.25, 1.33, None),
        (70.402, 1.2, 1.88202),
        (27.013, d25, None),  # 25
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
