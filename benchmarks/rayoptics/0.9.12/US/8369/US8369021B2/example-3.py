"""Zoom lens, 8 elements, 5.1 to 15 mm, f/3.6 to 6.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (11.07012, 5.83567, 2.899893),
    2: (4.68429, 9.6225, 2.899948),
    3: (0.96652, 16.10679, 2.900157),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.7882, -0.00010345, 2.5585e-06, -8.0305e-09, -3.3281e-10),
    2: (-0.6873, 0.00037938, 3.0503e-05, -7.0795e-07, 5.0351e-08),
    15: (-307.8406, 0.0015876, 4.2207e-05, 1.7732e-05, -1.7812e-06),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (10.0961, 0.8, 1.85135),  # 1
        (4.0283, 3.2496, None),
        (-45.7285, 0.8, 1.618),
        (16.3306, 0.78, None),
        (9.9066, 1.2, 1.84666),  # 5
        (23.4229, d6, None),
        (6.3806, 1.2, 1.755),
        (28.6099, 0.5, None),
        (0.0, 0.5, None),
        (6.6664, 1.0, 1.603),  # 10
        (-39.1993, 0.8, 2.0033),
        (11.0815, 0.7078, None),
        (18.6839, 1.5, 1.49782),
        (-10.6077, 0.8, 1.8061),
        (-47.7071, d15, None),  # 15
        (0.0, 0.5, 1.5168),
        (0.0, d17, None),  # 17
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
