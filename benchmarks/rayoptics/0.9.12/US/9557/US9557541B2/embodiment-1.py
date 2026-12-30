"""Zoom lens, 13 elements, 3.605 to 101.914 mm, f/1.39 to 3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.18  # no value depends on it

POSITIONS = {  # d7, d14, d20, d23
    1: (0.65, 28.16, 7.719, 5.371),
    2: (23.028, 5.782, 3.093, 9.998),
    3: (26.956, 1.855, 11.795, 1.296),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -9.45e-05, -1.93e-07, -6.11e-09, -4.4e-12),
    21: (0.0, -8.93e-05, -2.22e-06, 1.72e-07, -3.74e-09),
}  # fmt: skip


def rows(d7, d14, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (102.782, 1.4, 1.8),  # 1
        (35.245, 7.21, 1.497),
        (-699.798, 0.2, None),
        (37.959, 4.74, 1.497),
        (295.265, 0.15, None),  # 5
        (29.581, 3.43, 1.6968),
        (75.598, d7, None),
        (56.892, 0.8, 1.883),
        (6.049, 3.554, None),
        (-15.022, 0.6, 1.883),  # 10
        (32.341, 0.15, None),
        (15.789, 3.4, 1.84666),
        (-15.789, 0.6, 1.7725),
        (656.588, d14, None),
        (0.0, 0.35, None),  # 15
        (10.655, 3.94, 1.68997),
        (-531.095, 0.255, None),
        (12.414, 2.13, 1.58913),
        (32.968, 0.88, 1.8),
        (7.507, d20, None),  # 20
        (11.243, 4.05, 1.58913),
        (-8.233, 0.65, 1.84666),
        (-14.994, d23, None),
        (0.0, 2.41, 1.51633),
        (0.0, 2.2, None),  # 25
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
