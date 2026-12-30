"""Zoom lens, 9 elements, 7.004 to 32.883 mm, f/3.65 to 5.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.35  # no value depends on it

POSITIONS = {  # d3, d9, d16, d18, d22
    1: (1.2, 17.68973, 5.06505, 3.15619, 0.616951),
    2: (6.44583, 8.64336, 7.05421, 4.65619, 0.599914),
    3: (11.21094, 2.02068, 16.04619, 3.65619, 0.582779),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.6135, 0.0002638, 4.5816e-06, 2.6352e-08, 1.9053e-09),
    11: (-0.4533, -0.00022558, 8.332e-06, -1.7034e-06, 1.1403e-07),
    17: (3.2076, -0.00047218, -1.6094e-05, 6.4313e-07, -4.7706e-08),
}  # fmt: skip


def rows(d3, d9, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (19.3781, 0.9, 1.92286),  # 1
        (15.1303, 3.6, 1.64),
        (1360.2495, d3, None),
        (856.4488, 1.0, 1.8061),
        (6.549, 2.6, None),  # 5
        (-42.1238, 0.7, 1.754998),
        (20.0242, 0.2, None),
        (11.7248, 1.9, 1.808095),
        (136.4165, d9, None),
        (0.0, 1.5, None),  # 10
        (9.5506, 1.9, 1.58913),
        (-18.7188, 0.2, None),
        (6.6527, 2.7, 1.496999),
        (16.3792, 1.0, 1.805181),
        (4.7142, 1.0, None),  # 15
        (0.0, d16, None),
        (10.2245, 1.7, 1.51633),
        (48.5006, d18, None),
        (0.0, 0.553, 1.54437),
        (0.0, 0.513, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, d22, None),  # 22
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
