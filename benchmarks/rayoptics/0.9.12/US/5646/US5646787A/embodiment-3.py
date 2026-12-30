"""Zoom lens, 6 elements, 39.3 to 101.3 mm, f/4.66 to 9.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11
    1: (15.8037, 7.802038),
    2: (7.7314, 29.886924),
    3: (2.7, 65.396298),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.9793, -7.7289e-05, -5.175e-07, -1.8953e-09, 6.062e-11, -9.2184e-13),
    7: (2.359, 6.1437e-05, 4.2736e-07, -3.8212e-09, 9.7732e-11, -5.7392e-13),
}  # fmt: skip


def rows(d6, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (27.216, 2.0, 1.49271),  # 1
        (26.6873, 3.723, None),
        (591.4598, 1.5, 1.80518),
        (30.0723, 8.542, 1.61484),
        (-16.2005, 1.0, None),  # 5
        (0.0, d6, None),
        (-39.2669, 0.1, 1.5254),
        (-90.5659, 3.2, 1.58144),
        (-24.1773, 4.635, None),
        (-11.0715, 1.5, 1.72916),  # 10
        (-41.6818, d11, None),  # 11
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
