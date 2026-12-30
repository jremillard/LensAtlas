"""Zoom lens, 8 elements, 39.1 to 178 mm, f/4.12 to 9.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d16, d20
    1: (2.742, 8.6, 23.544, 7.415826),
    2: (18.742, 6.206, 10.823, 37.529556),
    3: (37.742, 1.452, 2.5, 72.613882),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -8.8023e-07, 5.1386e-09, -8.1296e-11, 4.4096e-13, -9.466e-16),
    5: (0.0, 1.7967e-05, 5.8381e-08, 6.6235e-12, -1.2325e-12, -2.7882e-15),
    8: (0.0, 3.1483e-05, 8.1801e-08, 2.4816e-09, -1.1818e-11, -4.7581e-14),
    15: (0.0, 9.4165e-06, 4.9688e-07, -1.6717e-08, 2.3099e-10, -2.4779e-14),
    17: (0.0, 6.8475e-07, -7.1551e-08, 4.7575e-09, -2.6013e-11, -3.5515e-15),
    18: (0.0, -1.9289e-05, -1.4117e-07, 2.5896e-09, 7.1357e-12, -1.3396e-13),
}  # fmt: skip


def rows(d4, d8, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (31.78, 1.8, 1.84666),  # 1
        (24.351, 0.5, None),
        (27.548, 5.0, 1.5168),
        (451.955, d4, None),
        (-52.414, 1.4, 1.807),  # 5
        (13.245, 0.5, None),
        (13.812, 4.6, 1.78472),
        (124.047, d8, None),
        (0.0, 11.0, 1.5168),
        (0.0, 0.4, None),  # 10
        (0.0, 0.5, None),
        (23.498, 1.735, 1.84666),
        (14.305, 0.3, None),
        (14.576, 4.7, 1.51728),
        (-20.905, 0.2, None),  # 15
        (0.0, d16, None),
        (-57.077, 4.3, 1.84666),
        (-23.984, 3.3, None),
        (-14.043, 1.302, 1.744),
        (198.656, d20, None),  # 20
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
