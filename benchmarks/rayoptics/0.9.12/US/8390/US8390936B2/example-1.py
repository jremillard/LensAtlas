"""Zoom lens, 11 elements, 4.26 to 62.98 mm, f/1.85 to 3.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d11, d18, d21
    1: (0.65, 19.8, 5.88, 6.79),
    2: (15.08, 5.38, 2.2, 10.46),
    3: (19.63, 0.82, 8.29, 4.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-0.906819, 3.08508e-05, -9.43703e-08, 5.8116e-09),
    17: (-0.296495, -0.000168284, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (37.524, 1.15, 1.84666),  # 1
        (20.941, 4.7, 1.60311),
        (991.493, 0.2, None),
        (20.344, 3.09, 1.6968),
        (56.718, d5, None),  # 5
        (43.614, 0.6, 1.883),
        (5.143, 2.38, None),
        (-22.11, 0.6, 1.7725),
        (12.639, 0.52, None),
        (10.317, 1.48, 1.92286),  # 10
        (54.045, d11, None),
        (9.76, 2.37, 1.58313),
        (-114.532, 1.4, None),
        (0.0, 2.3, None),
        (50.939, 0.6, 1.84666),  # 15
        (9.313, 0.13, None),
        (10.093, 1.94, 1.58313),
        (-64.391, d18, None),
        (15.566, 1.88, 1.804),
        (-16.628, 0.55, 1.92286),  # 20
        (-46.465, d21, None),
        (0.0, 1.0, 1.51633),
        (0.0, 1.0, None),  # 23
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
print(json.dumps(out))
