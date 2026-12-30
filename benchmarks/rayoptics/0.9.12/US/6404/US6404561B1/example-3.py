"""Zoom lens, 15 elements, 7.14 to 68.6 mm, f/2.33 to 3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d13, d20, d24, d30, d32
    1: (0.9, 30.489, 1.898, 0.46, 1.0, 3.691513),
    2: (30.274, 7.35, 3.215, 0.321, 7.634, 3.70808),
    3: (52.572, 0.5, 15.554, 9.254, 6.206, 3.681336),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 3.4691e-06, -7.3603e-08, 5.3336e-10),
    7: (0.0, -2.3921e-05, -2.4238e-07, -3.7119e-09),
    17: (0.0, -0.00029274, 7.6183e-06, -9.5192e-08),
    18: (0.0, -0.000122, 8.2935e-06, -1.0737e-07),
}  # fmt: skip


def rows(d5, d13, d20, d24, d30, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (81.973, 1.4, 1.847),  # 1
        (61.207, 5.961, 1.4931),
        (856.502, 0.1, None),
        (45.555, 4.773, 1.4931),
        (103.248, d5, None),  # 5
        (32.565, 1.8, 1.7725),
        (10.16, 6.937, None),
        (-34.736, 1.1, 1.71218),
        (32.109, 0.1, None),
        (23.896, 3.352, 1.84666),  # 10
        (-113.596, 2.273, None),
        (-15.197, 1.077, 1.4931),
        (-35.767, d13, None),
        (0.0, 0.0, None),
        (12.732, 2.253, 1.75847),  # 15
        (-343.551, 4.695, None),
        (-26.163, 1.5, 1.67227),
        (12.288, 0.685, None),
        (13.47, 2.599, 1.48749),
        (-17.432, d20, None),  # 20
        (3425.596, 0.899, 1.63197),
        (22.225, 0.827, None),
        (-596.274, 1.5, 1.7545),
        (-54.401, d24, None),
        (20.563, 4.14, 1.7545),  # 25
        (-33.868, 0.129, None),
        (-29.329, 2.8, 1.64867),
        (26.044, 0.101, None),
        (27.832, 4.882, 1.7985),
        (876.079, d30, None),  # 30
        (0.0, 3.0, 1.5168),
        (0.0, d32, None),  # 32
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
