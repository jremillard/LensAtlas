"""Zoom lens, 9 elements, 9.44 to 18.13 mm, f/3.99 to 5.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.47  # no value depends on it

POSITIONS = {  # d4, d15, d17
    1: (8.661, 3.7139, 10.589261),
    2: (4.5056, 0.6895, 17.768815),
    3: (0.5063, 4.9025, 17.554664),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.0452e-05, -1.5031e-08, -1.1694e-08, 2.125e-10),
    2: (-0.5079, -9.8591e-05, -1.9435e-06, -2.426e-07, 4.7837e-09),
}  # fmt: skip


def rows(d4, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (104.1787, 1.0, 1.85049),  # 1
        (5.3165, 2.5731, None),
        (11.0612, 2.0, 1.84666),
        (36.5497, d4, None),
        (17.0544, 1.0, 1.5927),  # 5
        (13.9075, 1.7, 1.755),
        (273.4983, 0.6787, None),
        (0.0, 0.1, None),
        (7.6462, 2.9795, 1.54814),
        (-7.9955, 1.9, 1.75692),  # 10
        (7.9335, 0.65, None),
        (87.1421, 1.0049, 1.59319),
        (-9.8241, 0.259, None),
        (69.228, 1.2, 1.59319),
        (-30.0898, d15, None),  # 15
        (-12.2369, 1.0, 1.64),
        (-15.2548, d17, None),  # 17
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
