"""Zoom lens, 28 elements, 4.7 to 51.7 mm, f/1.9 to 2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.24  # no value depends on it

POSITIONS = {  # d20, d29, d32, d53
    1: (0.91, 42.24, 7.5, 6.549806),
    2: (17.83, 22.98, 9.83, 6.548932),
    3: (43.89, 5.61, 1.15, 6.580395),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (6.522, -3.403e-06, 4.276e-07, 4.238e-09, -1.497e-11, -2.566e-12, 9.452e-16, 2.51e-16, -1.647e-18),
    10: (-1.57, -1.049e-08, -9.177e-08, 1.183e-08, -1.443e-10, -1.921e-11, 9.726e-13, -1.346e-14, -1.192e-17),
}  # fmt: skip


def rows(d20, d29, d32, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (165.85, 2.5, 1.7725),  # 1
        (35.66, 17.14, None),
        (313.07, 1.85, 1.755),
        (73.03, 14.14, None),
        (-71.15, 1.75, 1.816),  # 5
        (1331.58, 0.2, None),
        (128.37, 5.44, 1.76182),
        (-1469.61, 2.59, None),
        (-856.86, 7.1, 1.62041),
        (-75.56, 0.2, None),  # 10
        (285.54, 11.05, 1.497),
        (-71.55, 1.65, 1.801),
        (-110.35, 5.63, None),
        (92.44, 1.65, 2.0033),
        (51.21, 13.74, 1.497),  # 15
        (-212.52, 0.2, None),
        (105.2, 8.26, 1.48749),
        (-130.94, 0.2, None),
        (86.53, 4.76, 1.62041),
        (1175.88, d20, None),  # 20
        (30.09, 0.75, 1.883),
        (19.19, 2.63, None),
        (48.59, 0.75, 1.883),
        (17.03, 5.09, None),
        (-45.84, 6.09, 1.76182),  # 25
        (-11.66, 0.8, 1.883),
        (-159.14, 0.2, None),
        (36.2, 2.2, 1.78472),
        (105.94, d29, None),
        (-25.2, 0.75, 1.7725),  # 30
        (70.19, 2.45, 1.8081),
        (-111.78, d32, None),
        (0.0, 1.4, None),
        (1033.22, 3.32, 1.58913),
        (-45.38, 0.2, None),  # 35
        (-218.81, 1.72, 1.6485),
        (-152.23, 0.2, None),
        (46.65, 6.5, 1.51742),
        (-31.42, 1.2, 1.83481),
        (-107.01, 32.0, None),  # 40
        (73.44, 4.62, 1.6485),
        (-44.92, 4.99, None),
        (-37.28, 1.2, 1.883),
        (23.45, 6.23, 1.51633),
        (-46.99, 0.19, None),  # 45
        (38.25, 7.24, 1.48749),
        (-23.41, 1.2, 1.883),
        (-194.63, 0.2, None),
        (104.17, 4.96, 1.62041),
        (-32.1, 4.0, None),  # 50
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.5168),
        (0.0, d53, None),  # 53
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
