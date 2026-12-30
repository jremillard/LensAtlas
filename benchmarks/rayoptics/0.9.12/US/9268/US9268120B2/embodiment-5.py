"""Zoom lens, 29 elements, 18.5 to 120.25 mm, f/2.8 to 3.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 34
EPD = 0.93  # no value depends on it

POSITIONS = {  # d21, d26, d30, d33
    1: (0.68, 2.39, 39.84, 6.92),
    2: (25.34, 4.03, 10.82, 9.65),
    3: (41.04, 4.61, 3.22, 0.98),
}

ASPHERES = {  # surface: K, A4, A6, A8
    22: (31.5185, 3.02637e-06, -5.86837e-09, -4.69891e-12),
}  # fmt: skip


def rows(d21, d26, d30, d33):
    """Surfaces 1 to 52: radius (0 is flat), thickness, index."""
    return [
        (194.96209, 3.0, 1.772499),  # 1
        (50.4505, 23.69287, None),
        (-101.22704, 2.5, 1.772499),
        (610.40944, 0.19704, None),
        (112.46576, 6.06429, 1.92286),  # 5
        (287.65098, 4.8635, None),
        (-1837.00765, 7.27013, 1.651597),
        (-139.33725, 0.2, None),
        (-472.7038, 4.65675, 1.59522),
        (-165.62101, 8.66201, None),  # 10
        (-192.35145, 6.46656, 1.53715),
        (-83.47137, 0.99766, None),
        (-78.26046, 2.5, 1.8),
        (-123.92169, 0.2, None),
        (144.80685, 2.0, 1.84666),  # 15
        (65.69817, 13.00429, 1.496999),
        (-263.45069, 0.2, None),
        (131.23177, 9.46925, 1.496999),
        (-161.59164, 0.2, None),
        (61.37933, 6.25108, 1.73),  # 20
        (152.31744, d21, None),
        (123.3538, 1.2, 1.882997),
        (21.12344, 6.38054, None),
        (-167.62168, 4.3394, 1.84666),
        (-37.04472, 0.8, 1.772499),  # 25
        (-72.3721, d26, None),
        (-25.91341, 0.8, 1.834807),
        (270.81861, 0.16, None),
        (87.77809, 3.31174, 1.84666),
        (-85.3134, d30, None),  # 30
        (-31.89775, 0.9, 1.696797),
        (102.09398, 2.46844, 1.808095),
        (-290.1938, d33, None),
        (0.0, 1.28219, None),
        (0.0, 5.00427, 1.816),  # 35
        (-47.02989, 0.2, None),
        (121.66426, 4.0, 1.58913),
        (-162.68134, 0.2, None),
        (53.21128, 7.67575, 1.496999),
        (-49.60645, 1.2, 1.84666),  # 40
        (156.92657, 0.19575, None),
        (24.49279, 7.89416, 1.518229),
        (94.58401, 1.1, 1.772499),
        (36.97714, 21.17659, None),
        (55.51715, 6.46969, 1.805181),  # 45
        (-24.35459, 0.9, 1.882997),
        (62.39214, 8.45794, None),
        (118.59896, 6.86089, 1.43875),
        (-17.08788, 1.0, 2.0033),
        (-48.53765, 7.21499, None),  # 50
        (55.89004, 6.66022, 1.48749),
        (-58.04968, 39.99, None),  # 52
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
