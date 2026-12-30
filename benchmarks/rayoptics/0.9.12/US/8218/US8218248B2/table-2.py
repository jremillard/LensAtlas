"""Zoom lens, 6 elements, 5.15 to 24.26 mm, f/2.88 to 6.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (15.144, 5.167, 2.35),
    2: (3.206, 16.051, 1.91),
    3: (0.636, 26.344, 1.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000219313, 7.84036e-06, -1.0337e-07, 4.61724e-10),
    2: (-0.7929, -0.000124201, 4.04837e-06, 3.69912e-07, -7.82449e-09),
    5: (-1.6504, -5.03618e-06, -1.38917e-05, -1.2562e-06, 1.41548e-07),
    6: (0.0, 0.000302132, -4.13807e-07, -5.34812e-07, 1.66857e-07),
    11: (0.0, 0.000370888, -5.15475e-05, 2.50056e-06, -4.64811e-08),
    12: (0.0, 0.000918641, -9.43428e-05, 4.38505e-06, -7.72964e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (125.792, 1.0, 1.8047),  # 1
        (5.697, 2.32, None),
        (10.104, 1.528, 1.94595),
        (18.412, d4, None),
        (6.131, 1.65, 1.4971),  # 5
        (-21.116, 0.119, None),
        (8.092, 1.969, 1.83481),
        (-5.976, 0.4, 1.6727),
        (3.617, 1.08, None),
        (0.0, d10, None),  # 10
        (18.762, 1.845, 1.58313),
        (-17.649, d12, None),
        (0.0, 0.8, 1.5168),
        (0.0, 0.7, None),  # 14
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
