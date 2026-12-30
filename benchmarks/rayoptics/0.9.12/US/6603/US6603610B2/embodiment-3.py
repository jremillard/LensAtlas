"""Zoom lens, 9 elements, 30.88 to 30.9 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d17
    1: (1e10, 6.69, 37.33),
    2: (1536.11, 6.49, 37.95),
    3: (199.24, 5.16, 41.94),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, 2.06e-05, 3.649e-08, -5.445e-11),
}  # fmt: skip


def rows(d8, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (68.996, 5.35, 1.72916),  # 1
        (1151.913, 0.15, None),
        (249.758, 1.67, 1.64769),
        (24.275, 4.19, None),
        (72.171, 1.2, 1.618),  # 5
        (21.571, 8.8, None),
        (35.383, 5.0, 1.801),
        (-241.619, d8, None),
        (-52.258, 1.7, 1.53172),
        (18.699, 8.56, 1.804),  # 10
        (-57.906, 0.7, None),
        (0.0, 6.64, None),
        (-20.551, 1.5, 1.84666),
        (54.517, 4.16, 1.7275),
        (-44.919, 0.1, None),  # 15
        (-302.291, 4.36, 1.7725),
        (-23.318, d17, None),  # 17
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
