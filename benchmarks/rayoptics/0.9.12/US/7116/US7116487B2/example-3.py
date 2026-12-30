"""Zoom lens, 15 elements, 14.36 to 139.5 mm, f/3.52 to 4.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d27
    1: (0.97, 15.4, 1.0, 11.17, 2.2),
    2: (15.78, 5.61, 10.9, 8.68, 19.88),
    3: (40.0, 1.21, 26.6, 3.48, 8.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.02356e-05, 2.95186e-09, -2.21364e-10, 1.05286e-12),
    17: (0.0, -4.67672e-05, -1.30812e-07, 4.52729e-10, -2.21549e-11),
    22: (0.0, 2.27047e-05, -1.28307e-08, 4.31712e-11, -9.83443e-14),
    27: (0.0, -4.1104e-05, 1.1857e-07, -2.52218e-10, 2.96812e-13),
}  # fmt: skip


def rows(d5, d13, d19, d22, d27):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (98.486, 1.7, 1.80518),  # 1
        (48.098, 9.5, 1.497),
        (-449.337, 0.1, None),
        (41.194, 5.95, 1.713),
        (118.58, d5, None),  # 5
        (41.612, 1.5, 1.72916),
        (10.021, 5.66, None),
        (-21.37, 0.7, 1.7725),
        (31.263, 0.1, None),
        (25.595, 3.55, 1.84666),  # 10
        (-23.685, 1.08, None),
        (-16.841, 0.7, 1.7725),
        (-3028.008, d13, None),
        (0.0, 0.6, None),
        (17.225, 2.75, 1.61772),  # 15
        (-9104.928, 6.41, None),
        (27.817, 5.0, 1.497),
        (-14.018, 0.55, 1.80518),
        (-33.314, d19, None),
        (352.923, 4.2, 1.48749),  # 20
        (-19.723, 13.68, 1.801),
        (-27.952, d22, None),
        (-24.739, 1.4, 1.801),
        (37.589, 3.25, 1.84666),
        (-157.09, 0.1, None),  # 25
        (43.407, 3.75, 1.497),
        (-93.811, d27, None),
        (0.0, 2.46, 1.54771),
        (0.0, 1.0, 1.51633),
        (0.0, 0.5, None),  # 30
        (0.0, 0.7, 1.51633),
        (0.0, 1.22, None),  # 32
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
