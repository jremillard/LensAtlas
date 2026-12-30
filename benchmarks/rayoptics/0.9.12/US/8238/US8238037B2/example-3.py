"""Zoom lens, 13 elements, 4.03 to 60.4 mm, f/1.44 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d13, d15, d23, d24, d27
    1: (0.67, 20.38, 15.07, 1.82, 6.52, 2.39),
    2: (24.0, 5.44, 3.52, 4.96, 6.75, 6.45),
    3: (31.14, 2.49, 2.49, 1.82, 14.22, 3.14),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.169151, -1.86873e-05, 4.64592e-08, 4.26211e-11),
    17: (377.584, 3.91154e-05, 0.0, 0.0),
    25: (-1.0969, 2.87914e-05, 1.34795e-07, -9.4775e-10),
}  # fmt: skip


def rows(d5, d13, d15, d23, d24, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (54.64, 1.8, 2.00069),  # 1
        (34.577, 6.89, 1.497),
        (-812.948, 0.2, None),
        (34.217, 4.19, 1.6968),
        (144.255, d5, None),  # 5
        (122.143, 1.0, 1.6968),
        (12.086, 2.31, None),
        (35.693, 0.8, 1.6968),
        (8.726, 3.65, None),
        (-66.571, 0.8, 1.7725),  # 10
        (27.287, 0.68, None),
        (15.678, 1.89, 1.92286),
        (42.596, d13, None),
        (0.0, 0.7, None),
        (0.0, d15, None),  # 15
        (12.052, 3.48, 1.85996),
        (-274.243, 2.32, None),
        (133.251, 0.8, 1.84666),
        (9.81, 0.67, None),
        (17.032, 0.8, 1.84666),  # 20
        (10.734, 0.0, None),
        (10.734, 2.78, 1.713),
        (-57.402, d23, None),
        (0.0, d24, None),
        (15.599, 3.0, 1.85996),  # 25
        (-28.0, 0.7, 1.92286),
        (-348.934, d27, None),
        (0.0, 2.38, 1.51633),
        (0.0, 1.63, None),  # 29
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
print(json.dumps(out))
