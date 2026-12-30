"""Compact zoom with a diffractive surface, 39.34 to 126.05 mm, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10
    1: (17.15925, 8.5),
    2: (6.8199, 41.74),
    3: (2.2, 89.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.000300588, -2.41492e-06, 2.90371e-08, -2.19237e-10, 4.57978e-15, 0.0),
    2: (0.0, -0.00027163, -2.35047e-06, 4.79973e-08, 2.03907e-11, -3.91188e-12, 0.0),
    6: (-2.36191, 6.49006e-05, 2.93084e-07, -5.4219e-08, 1.39535e-09, -1.39629e-11, 5.26702e-14),
    7: (0.0, -2.31838e-05, 1.66119e-06, -9.1637e-08, 1.8039e-09, -1.60926e-11, 5.56519e-14),
    8: (0.0, -2.31763e-05, 1.66113e-06, -9.16378e-08, 1.8039e-09, -1.60926e-11, 5.56512e-14),
}  # fmt: skip


def rows(d5, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (26.41476, 2.5, 1.76182),  # 1
        (15.01391, 3.4823, None),
        (113.23865, 3.74298, 1.56883),
        (-12.68605, 1.7, None),
        (0.0, d5, None),  # 5
        (-46.65734, 3.2, 1.52542),
        (-21.98569, 0.0, 1001.0),
        (-21.98589, 4.08749, None),
        (-11.23818, 1.0, 1.6485),
        (-82.2886, d10, None),  # 10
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
