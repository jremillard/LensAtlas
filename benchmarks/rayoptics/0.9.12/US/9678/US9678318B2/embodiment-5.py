"""Zoom lens, 27 elements, 14 to 56 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31
EPD = 0.7  # no value depends on it

POSITIONS = {  # d19, d27, d30
    1: (1.0, 32.19, 2.7),
    2: (17.72, 13.5, 4.67),
    3: (28.94, 4.68, 2.27),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (1.1593, 3.25637e-07, -7.92964e-12, 8.93227e-15),
    9: (-49.6791, 8.83515e-07, 5.16367e-10, 5.70862e-14),
    20: (8.19089, 5.61681e-06, -9.29022e-09, 2.7853e-11),
}  # fmt: skip


def rows(d19, d27, d30):
    """Surfaces 1 to 48: radius (0 is flat), thickness, index."""
    return [
        (81.52156, 2.8, 1.772499),  # 1
        (35.50574, 31.30681, None),
        (667.71915, 2.2, 1.772499),
        (90.59457, 4.47839, None),
        (197.06072, 2.2, 1.834807),  # 5
        (43.33682, 11.33919, 1.92286),
        (113.32971, 2.55719, None),
        (115.11681, 9.51685, 1.496999),
        (-220.41107, 0.2, None),
        (185.45912, 9.63439, 1.618),  # 10
        (-80.00592, 2.0, 1.84666),
        (-857.6812, 5.60166, None),
        (-547.42488, 2.0, 1.84666),
        (96.5003, 8.54469, 1.496999),
        (-175.7455, 0.2, None),  # 15
        (248.42762, 12.85098, 1.59522),
        (-58.7723, 0.2, None),
        (56.55329, 6.43207, 1.76385),
        (271.97337, d19, None),
        (75.52289, 1.3, 1.816),  # 20
        (16.38581, 7.94998, None),
        (-35.35061, 0.9, 1.754998),
        (54.49701, 0.2, None),
        (38.34698, 4.04203, 1.84666),
        (-56.47379, 2.18661, None),  # 25
        (-20.15327, 0.9, 1.882997),
        (-29.29552, d27, None),
        (-28.24173, 0.9, 1.729157),
        (136.5883, 2.26264, 1.84666),
        (-177.80079, d30, None),  # 30
        (0.0, 1.80831, None),
        (1876.46717, 5.41221, 1.816),
        (-31.64154, 0.2, None),
        (60.10061, 8.24256, 1.496999),
        (-27.12183, 1.2, 2.001),  # 35
        (-126.12274, 0.2, None),
        (27.44643, 3.25073, 1.612929),
        (38.53198, 22.34855, None),
        (-524.1233, 5.2159, 1.517417),
        (-56.46271, 11.54753, None),  # 40
        (111.79736, 8.05123, 1.496999),
        (-19.14232, 0.85, 1.95375),
        (-87.28015, 3.16563, None),
        (436.69471, 5.3244, 1.95906),
        (-41.20307, 0.85, 2.001),  # 45
        (62.31899, 0.38161, None),
        (43.43683, 7.60385, 1.496999),
        (-41.28677, 41.02, None),  # 48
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
