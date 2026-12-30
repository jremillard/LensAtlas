"""Zoom lens, 24 elements, 9.5 to 437 mm, f/1.95 to 3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 0.48  # no value depends on it

POSITIONS = {  # d10, d15, d19, d22
    1: (1.5, 10.12, 132.15, 5.68),
    2: (81.22, 11.86, 36.3, 20.07),
    3: (124.08, 5.85, 18.14, 1.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, 4.82854e-06, -2.01744e-10, -1.30529e-11, 2.38031e-14, -6.84349e-18),
}  # fmt: skip


def rows(d10, d15, d19, d22):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (370.02646, 3.0, 1.834807),  # 1
        (131.86151, 1.5, None),
        (133.46339, 16.38563, 1.43387),
        (7187.78298, 11.17261, None),
        (202.29537, 9.36451, 1.43387),  # 5
        (1054.40766, 0.2, None),
        (140.18738, 13.98146, 1.43387),
        (5362.33392, 0.19044, None),
        (136.38892, 9.58102, 1.43387),
        (460.10675, d10, None),  # 10
        (-246.39748, 1.5, 2.001),
        (41.25686, 5.09603, None),
        (-181.7348, 1.4, 1.772499),
        (23.67232, 4.0, 1.95906),
        (27.39621, d15, None),  # 15
        (46.55905, 5.46738, 1.808095),
        (-90.5419, 4.5418, None),
        (-46.44439, 1.3, 1.800999),
        (-534.31593, d19, None),
        (-64.24834, 1.3, 1.719995),  # 20
        (58.78556, 3.96241, 1.84666),
        (468.76146, d22, None),
        (0.0, 1.0, None),
        (923.64595, 4.91892, 1.603112),
        (-61.85636, 0.5, None),  # 25
        (155.97437, 4.02784, 1.48749),
        (-268.94033, 0.5, None),
        (83.42956, 7.70939, 1.496999),
        (-53.53663, 1.3, 1.84666),
        (-411.57741, 2.0, None),  # 30
        (42.855, 3.61675, 1.84666),
        (55.39285, 1.64325, None),
        (57.75069, 2.0, 1.772499),
        (39.95983, 37.0, None),
        (52.82333, 5.43187, 1.53775),  # 35
        (-76.23055, 1.5, None),
        (272.63517, 1.2, 1.882997),
        (29.56272, 4.22056, 1.54072),
        (215.80524, 1.0, None),
        (57.33409, 5.3546, 1.51633),  # 40
        (-33.67642, 1.2, 1.882997),
        (135.60334, 1.00331, None),
        (89.87263, 2.99909, 1.717362),
        (-98.7291, 5.28362, None),
        (0.0, 33.0, 1.60859),  # 45
        (0.0, 13.2, 1.5168),
        (0.0, 8.9, None),  # 47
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
