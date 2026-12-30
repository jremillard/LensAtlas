"""Projection zoom lens, 17 elements, 36.88 to 44.99 mm, f/2.28 to 2.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d14, d17, d27, d33
    1: (12.41, 62.12, 68.8, 5.79, 0.8, 17.41),
    2: (12.41, 23.86, 74.32, 15.89, 10.14, 30.71),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.359, 4.31358e-07, -5.25336e-11, -3.1548e-15, -5.85567e-19, 1.67212e-22, -8.08883e-26, 7.51322e-30),
    4: (-0.436, 3.75384e-07, -1.02383e-10, 2.70128e-14, -3.13601e-17, 8.61565e-21, -1.31064e-24, 9.94791e-29),
}  # fmt: skip


def rows(d4, d12, d14, d17, d27, d33):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (308.288, 10.321, 1.51633),  # 1
        (784.171, 0.3, None),
        (105.87, 5.0, 1.53116),
        (70.725, d4, None),
        (89.839, 4.0, 1.80518),  # 5
        (47.932, 20.35, None),
        (206.978, 3.5, 1.62299),
        (66.313, 21.122, None),
        (-81.016, 5.0, 1.497),
        (190.501, 17.425, None),  # 10
        (211.197, 18.846, 1.59551),
        (-107.12, d12, None),
        (113.357, 4.985, 1.84666),
        (187.335, d14, None),
        (0.0, 5.0, None),  # 15
        (92.384, 3.844, 1.48749),
        (187.44, d17, None),
        (-169.646, 6.412, 1.48749),
        (-60.995, 2.293, None),
        (-56.482, 2.6, 1.8061),  # 20
        (161.785, 1.67, None),
        (132.347, 11.863, 1.8061),
        (-99.21, 23.14, None),
        (171.455, 15.592, 1.497),
        (-63.49, 2.198, None),  # 25
        (-58.089, 2.0, 1.8061),
        (-134.958, d27, None),
        (332.428, 13.473, 1.48749),
        (-72.47, 0.2, None),
        (-82.011, 2.8, 1.8061),  # 30
        (85.82, 1.789, None),
        (93.62, 13.09, 1.497),
        (-225.21, d33, None),
        (148.929, 10.391, 1.84666),
        (-406.462, 10.0, None),  # 35
        (0.0, 66.0, 1.5168),
        (0.0, 23.0, None),  # 37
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
print(json.dumps(out))
