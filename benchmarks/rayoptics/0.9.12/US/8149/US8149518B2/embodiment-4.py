"""Zoom lens, 26 elements, 9 to 1080 mm, f/1.85 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 27
EPD = 0.45  # no value depends on it

POSITIONS = {  # d10, d17, d26, d51
    1: (2.45, 266.96, 3.0, 11.999922),
    2: (168.66, 47.72, 56.04, 11.966304),
    3: (178.72, 1.55, 92.14, 11.895822),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (-25323.4, 4.56143e-08, -4.01855e-10, 5.83466e-13),
    19: (5225.65, 7.56908e-08, 4.43142e-11, 5.81615e-15),
    25: (0.706928, -7.97058e-07, -3.06932e-11, 5.53078e-14),
}  # fmt: skip


def rows(d10, d17, d26, d51):
    """Surfaces 1 to 51: radius (0 is flat), thickness, index."""
    return [
        (-11085.52629, 6.0, 1.834),  # 1
        (366.39224, 2.0, None),
        (366.33521, 27.00702, 1.43387),
        (-511.80109, 21.17174, None),
        (372.20232, 19.83982, 1.43387),  # 5
        (-1479.50066, 0.25, None),
        (245.68034, 20.46217, 1.43387),
        (2299.11088, 0.25, None),
        (168.82452, 16.31057, 1.43387),
        (351.25507, d10, None),  # 10
        (601.98699, 1.81818, 2.0033),
        (36.34175, 8.3115, None),
        (-66.04016, 1.81818, 1.654115),
        (39.82221, 9.95263, 1.94595),
        (-130.21287, 3.20252, None),  # 15
        (-52.95646, 1.81818, 1.882997),
        (2514.09614, d17, None),
        (110.19527, 12.38646, 1.48749),
        (-3659.27977, 0.18378, None),
        (101.36322, 15.58187, 1.59201),  # 20
        (-419.10578, 0.18378, None),
        (72.5533, 2.2973, 1.902),
        (44.82067, 25.61434, 1.43875),
        (-580.79754, 0.18378, None),
        (181.22978, 6.03769, 1.48749),  # 25
        (-2455.34903, d26, None),
        (0.0, 2.23386, None),
        (-243.48684, 1.4, 1.816),
        (26.64673, 0.2, None),
        (25.99101, 5.62244, 1.84666),  # 30
        (95.22679, 7.03139, None),
        (-44.06688, 1.4, 1.882997),
        (4251.06997, 3.17771, None),
        (-71.61515, 1.8, 1.754998),
        (212.95699, 3.37045, 1.84666),  # 35
        (-197.8509, 3.03, None),
        (0.0, 15.53311, 1.620411),
        (-219.20299, 5.66968, None),
        (174.52518, 6.71463, 1.48749),
        (-48.43461, 0.2, None),  # 40
        (-387.96155, 1.6, 1.882997),
        (35.62364, 10.6794, 1.48749),
        (-41.06364, 0.2, None),
        (1254.75269, 8.17618, 1.567322),
        (-27.12766, 1.6, 1.882997),  # 45
        (-198.34409, 0.2, None),
        (57.86726, 8.08513, 1.48749),
        (-48.852, 14.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),  # 50
        (0.0, d51, None),  # 51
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
