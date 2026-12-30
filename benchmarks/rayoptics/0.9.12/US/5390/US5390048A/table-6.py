"""Projection lens, 9 elements, 58.871 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 859.7812  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.377837, -2.34851e-07, 4.6747e-12, 2.11586e-16, 2.25164e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (140.785, 3.0, 1.59143),  # 1
    (44.731, 11.0, None),
    (208.67, 8.5, 1.62408),
    (-247.3, 0.2, None),
    (89.943, 3.0, 1.66152),  # 5
    (47.174, 56.86, None),
    (-626.202, 2.0, 1.6966),
    (33.179, 7.5, 1.62408),
    (-350.264, 64.79, None),
    (-191.008, 2.0, 1.79192),  # 10
    (143.188, 7.6, 1.51825),
    (-104.504, 0.3, None),
    (-319.534, 6.7, 1.51825),
    (-91.674, 0.2, None),
    (249.803, 8.5, 1.51825),  # 15
    (-104.015, 170.6307, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
