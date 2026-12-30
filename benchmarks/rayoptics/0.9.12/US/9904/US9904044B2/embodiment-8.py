"""Zoom lens, 19 elements, 15 to 45 mm, f/2.41 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.75  # no value depends on it

POSITIONS = {  # d12, d15, d17, d23, d27, d30, d35
    1: (24.52, 0.5, 0.4, 14.65, 1.59, 2.36, 40.987933),
    2: (8.68, 3.15, 13.59, 8.41, 6.24, 3.95, 40.999286),
    3: (4.72, 0.5, 20.2, 2.27, 11.64, 4.68, 40.986906),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (2.25376, 2.38111e-06, -5.36706e-10, -1.36021e-12, 2.70681e-15, -1.78443e-18),
    16: (-0.803251, -4.09302e-06, 1.86617e-08, -5.14357e-10, 3.51384e-12, -1.06379e-14),
    17: (0.488557, -4.09768e-06, -6.59431e-10, -2.1967e-10, 1.82277e-12, -6.8951e-15),
}  # fmt: skip


def rows(d12, d15, d17, d23, d27, d30, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (56.472, 2.8, 1.651597),  # 1
        (28.188, 6.2, None),
        (32.615, 2.0, 1.729157),
        (21.98, 13.32, None),
        (-49.732, 1.8, 1.496999),  # 5
        (37.332, 1.31, None),
        (51.024, 4.83, 1.647689),
        (117.338, 1.81, None),
        (-272.351, 3.93, 1.51633),
        (-43.468, 2.5, None),  # 10
        (-528.451, 1.68, 1.92286),
        (241.848, d12, None),
        (45.558, 1.5, 2.00069),
        (33.237, 5.25, 1.59522),
        (-106.481, d15, None),  # 15
        (40.571, 5.55, 1.496999),
        (-69.99, d17, None),
        (0.0, 3.0, None),
        (-79.784, 1.0, 1.882997),
        (15.234, 3.46, 1.808095),  # 20
        (-686.219, 1.16, None),
        (-35.503, 1.0, 1.816),
        (60.738, d23, None),
        (-187.45, 4.0, 1.53775),
        (-30.075, 0.2, None),  # 25
        (33.121, 6.32, 1.43875),
        (-215.883, d27, None),
        (66.857, 3.35, 1.92286),
        (-2017.462, 1.0, 2.00069),
        (29.686, d30, None),  # 30
        (48.297, 8.5, 1.729157),
        (-33.333, 0.8, 2.00069),
        (-118.506, 0.2, None),
        (114.93, 5.5, 1.53775),
        (-67.536, d35, None),  # 35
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
