"""Zoom lens, 18 elements, 18.595 to 193.923 mm, f/3.61 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d21, d31, d33
    1: (2.368, 23.835, 8.123, 34.423, 2.11658),
    2: (30.147, 10.12, 2.983, 60.439, 2.11604),
    3: (53.678, 1.0, 1.6, 76.004, 2.1286),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, 2.12877e-05, -5.34987e-08, 2.00628e-10, -2.84803e-13),
    16: (-1.0, 2.01794e-06, -1.40982e-07, 2.44151e-09, -1.40006e-11),
    22: (-1.0, -2.02994e-05, 6.13913e-08, -5.64655e-10, 1.95935e-12),
}  # fmt: skip


def rows(d5, d14, d21, d31, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (111.321, 1.3, 1.84666),  # 1
        (64.506, 7.42, 1.497),
        (-1012.345, 0.1, None),
        (57.981, 5.49, 1.72916),
        (170.001, d5, None),  # 5
        (179.214, 0.02, 1.5361),
        (85.755, 1.0, 1.835),
        (13.801, 6.32, None),
        (-29.987, 1.0, 1.8042),
        (42.487, 0.1, None),  # 10
        (31.348, 4.9, 1.84666),
        (-31.348, 2.14, None),
        (-18.793, 1.0, 1.7725),
        (-51.216, d14, None),
        (0.0, 0.6, None),  # 15
        (40.097, 0.2, 1.5361),
        (51.832, 3.32, 1.43875),
        (-49.648, 0.1, None),
        (23.243, 5.04, 1.51742),
        (-30.167, 1.0, 1.834),  # 20
        (56.344, d21, None),
        (33.426, 0.2, 1.5361),
        (44.636, 3.83, 1.58913),
        (-42.765, 0.1, None),
        (68.985, 3.1, 1.58144),  # 25
        (-90.275, 1.12, None),
        (-191.78, 1.0, 1.834),
        (21.191, 1.73, None),
        (135.373, 4.55, 1.58144),
        (-19.524, 1.0, 1.76182),  # 30
        (-36.336, d31, None),
        (4.0, 1.5168, None),
        (0.0, d33, None),  # 33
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
