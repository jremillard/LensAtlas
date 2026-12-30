"""Projection lens, 15 elements, focal length 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-1.0, 0.01464, 0.001391, -0.0007448, 8.97e-05, 4.66e-07, -6.661e-07, -6.529e-09, 3.303e-09, 4.719e-10, -4.71e-11),
    2: (-1.0, 0.01888, -0.002263, 0.0002328, -2.492e-05, -2.738e-06, 1.879e-07, 6.61e-08, -4.356e-09, -3.551e-11, -4.775e-12),
    19: (0.0, 0.0, 0.0138, 0.003102, 0.003367, -0.003984, -0.001449, 0.00162, -0.0002626, -9.107e-05, 2.152e-05),
    20: (0.0, 0.0, 0.03106, 0.005378, -0.001007, 0.0002838, -0.00102, -7.308e-05, -2.448e-05, 0.0002364, -7.891e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-11.39, 1.116, 1.491),  # 1
    (54.08, 1.366, None),
    (8.023, 0.479, 1.713),
    (4.58, 0.925, None),
    (6.37, 0.479, 1.773),  # 5
    (3.511, 1.615, None),
    (-79.3, 0.481, 1.805),
    (4.03, 1.41, None),
    (22.4, 1.11, 1.773),
    (2.757, 1.964, 1.689),  # 10
    (-146.066, 1.964, None),
    (6.31, 1.42, 1.847),
    (-6.99, 0.0, None),
    (0.0, 0.195, None),
    (-4.99, 0.658, 1.773),  # 15
    (5.931, 0.048, None),
    (3.21, 0.923, 1.487),
    (-4.368, 0.068, None),
    (-4.92, 0.48, 1.51),
    (-6.22, 0.224, None),  # 20
    (-10.3, 0.191, 1.806),
    (3.52, 1.332, 1.497),
    (-3.224, 0.048, None),
    (-17.0, 0.193, 1.805),
    (4.6, 1.292, 1.497),  # 25
    (-6.036, 0.048, None),
    (11.4, 1.63, 1.497),
    (-3.94, 1.476, None),
    (0.0, 4.106, 1.517),
    (0.0, 0.006548143, None),  # 30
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
