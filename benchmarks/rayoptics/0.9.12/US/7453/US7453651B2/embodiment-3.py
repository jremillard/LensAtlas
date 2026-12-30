"""Zoom lens, 7 elements, 6.46 to 18.4 mm, f/2.88 to 5.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (16.58, 5.16, 0.66, 0.477124),
    2: (7.5, 4.45, 4.57, 0.482999),
    3: (2.14, 3.41, 11.35, 0.466398),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.000712764, -5.08827e-05, 2.01876e-06, -4.10348e-08, 3.54643e-10, 1.51903e-13, -1.41468e-14),
    2: (0.0, 0.000597221, -4.57095e-05, 9.60821e-08, 8.1612e-08, -2.67099e-09, 6.5935e-12, 3.69631e-13),
    7: (0.0, -0.000414341, 2.94773e-05, -7.68014e-06, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 0.000559183, 5.54594e-05, -1.17581e-05, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (87.031, 0.72, 1.76802),  # 1
        (6.236, 2.9, None),
        (9.137, 1.53, 1.84666),
        (14.459, d4, None),
        (8.061, 1.3, 1.497),  # 5
        (-37.43, 0.35, None),
        (4.219, 1.64, 1.497),
        (8.45, 0.3, None),
        (5.955, 0.4, 2.1312),
        (3.709, 2.73, None),  # 10
        (-1951.477, 1.02, 1.5927),
        (-11.787, d12, None),
        (-9.433, 0.8, 1.5247),
        (-19.894, d14, None),
        (0.0, 0.64, 1.54892),  # 15
        (0.0, 0.64, None),
        (0.0, 0.64, 1.5168),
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
