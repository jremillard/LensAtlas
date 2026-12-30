"""Zoom lens, 7 elements, 22.88 to 57.6 mm, f/5 to 10.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (7.97, 4.441985),
    2: (4.83, 13.658962),
    3: (2.4, 31.64142),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.9428, -4.0052e-05, -4.0035e-06, -1.183e-07, -4.626e-09, 0.0),
    2: (566.48, 2.3061e-05, -2.8567e-06, -1.927e-07, -1.9432e-09, 0.0),
    10: (736.36, 0.00022784, 1.4286e-06, 2.1477e-07, -3.2261e-09, 3.2913e-11),
    11: (769.79, 1.8396e-05, 3.9823e-06, -7.0654e-09, 4.6889e-10, 4.9756e-11),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (15.028, 1.7, 1.58313),  # 1
        (157.435, 1.0, None),
        (-21.489, 0.7, 1.834),
        (32.423, 2.0, None),
        (102.535, 0.6, 1.834),  # 5
        (10.415, 2.61, 1.54072),
        (-15.255, 0.2, None),
        (22.571, 2.09, 1.48749),
        (-11.23, d9, None),
        (172.4, 1.7, 1.583),  # 10
        (169.3, 4.38, None),
        (-7.031, 0.8, 1.7725),
        (-25.479, d13, None),  # 13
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
