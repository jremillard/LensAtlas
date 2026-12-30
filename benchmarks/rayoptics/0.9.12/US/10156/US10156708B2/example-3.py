"""Projection zoom lens, 9 elements, 16.9 to 20.28 mm, f/1.6 to 1.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.84  # no value depends on it

POSITIONS = {  # d6, d17, d19
    1: (9.911, 0.994, 6.767),
    2: (5.247, 5.994, 6.431),
    3: (1.008, 10.373, 6.291),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.5508e-05, 0.0, 0.0, 0.0, 0.0),
    4: (-2.4016, 4.2318e-05, -2.7338e-07, 7.1387e-10, -1.4059e-12, 0.0),
    10: (-3.7512, 0.00022219, -1.5765e-06, -1.4739e-08, 2.2127e-10, -8.2619e-13),
    11: (-1.8239, 0.00050496, -3.6815e-06, 1.2161e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d17, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (42.958, 1.8, 1.7432),  # 1
        (17.378, 5.048, None),
        (23.527, 2.2, 1.53116),
        (13.929, 13.02, None),
        (41.582, 3.0, 1.6727),  # 5
        (141.88, d6, None),
        (23.046, 4.3, 1.7859),
        (84.433, 10.0, None),
        (0.0, 6.63, None),
        (-10.117, 1.2, 1.83441),  # 10
        (-14.658, 0.829, None),
        (-22.587, 1.3, 1.7552),
        (63.856, 0.1, None),
        (69.186, 4.4, 1.59522),
        (-29.359, 0.2, None),  # 15
        (325.331, 7.0, 1.497),
        (-16.969, d17, None),
        (31.996, 4.2, 1.62041),
        (312.595, d19, None),
        (0.0, 25.75, 1.5168),  # 20
        (0.0, 3.35, None),  # 21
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
