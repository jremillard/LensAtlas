"""US9261686B2/example-4: zoom lens, 9 elements, 28.82 to 67.9 mm, f/3.59 to 5.74. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d14, d16
    1: (28.82, 3.59, 28.668, 2.99, 4.959),
    2: (44.26, 4.5, 11.704, 8.085, 8.477),
    3: (67.9, 5.74, 1.2, 14.42, 16.115),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -3.98377e-06, -5.79927e-08, 4.30524e-10),
    8: (0.0, 1.00321e-05, -4.12693e-08, 3.39391e-10),
    13: (0.0, 2.63642e-05, -3.31405e-07, 1.10828e-08),
    14: (0.0, 3.68743e-05, -3.76569e-07, 1.27129e-08),
    16: (0.0, 2.00869e-05, -1.53748e-07, 6.54544e-10),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.0816, 1.5, (1.8348, 42.72)),  # 1
        (18.3083, 8.527, None),
        (-130.0576, 1.0, (1.744, 44.72)),
        (47.1173, 1.619, None),
        (31.3904, 2.503, (1.9229, 20.88)),  # 5
        (57.9296, d6, None),
        (21.275, 3.573, (1.5831, 59.46)),
        (-91.5125, 3.432, None),
        (0.0, 1.2, None),  # 9: stop
        (22.7124, 3.075, (1.497, 81.61)),  # 10
        (-50.8068, 0.9, (1.6398, 34.57)),
        (16.8378, 3.965, None),
        (29.9134, 2.5, (1.5831, 59.46)),
        (-58.0071, d14, None),
        (-275.9198, 0.8, (1.6935, 53.2)),  # 15
        (27.696, d16, None),
        (-41.2519, 3.12, (1.7495, 35.04)),
        (-27.9283, 30.521, None),
        (0.0, 2.5, (1.5168, 64.2)),
        (0.0, 1.0, None),  # 20
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
