"""Zoom lens, 8 elements, 4.495 to 12.9 mm, f/2.608 to 4.489. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d13, d15, d20
    1: (14.27434, 2.53628, 0.92173, 1.209979),
    2: (3.90534, 7.27318, 1.80916, 1.206578),
    3: (1.5, 14.59773, 1.00286, 1.209495),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00036379, 1.7551e-05, -1.2517e-06),
    11: (0.0, -0.0023148, -0.00010121, -1.9212e-05),
}  # fmt: skip


def rows(d6, d13, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (12.6404, 0.7, 1.8061),  # 1
        (5.3585, 1.8, None),
        (-1052.2383, 0.7, 1.834),
        (10.1978, 0.8, None),
        (9.5874, 1.8, 1.84666),  # 5
        (78.2817, d6, None),
        (0.0, 1.2, None),
        (4.6302, 2.5, 1.8061),
        (45.0, 0.7, 1.84666),
        (4.604, 0.5, None),  # 10
        (9.9218, 2.0, 1.6935),
        (-10.0, 0.7, 1.834),
        (-165.7669, d13, None),
        (9.9392, 1.8, 1.60311),
        (-128.8622, d15, None),  # 15
        (0.0, 0.8, 1.51633),
        (0.0, 1.5, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, d20, None),  # 20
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
