"""Zoom lens, 12 elements, 1 to 11.99 mm, f/1.8 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d18, d25
    1: (0.18, 4.03, 1.64, 0.3731268),
    2: (2.56, 1.65, 0.65, 1.363274),
    3: (3.95, 0.26, 1.41, 0.6082855),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (2.468, -0.02405, -0.0001233, -0.001272, -0.0002165),
}  # fmt: skip


def rows(d5, d11, d18, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (9.634, 0.255, 1.84666),  # 1
        (4.96, 1.139, 1.60311),
        (-41.062, 0.039, None),
        (4.101, 0.599, 1.713),
        (9.967, d5, None),  # 5
        (6.071, 0.117, 1.883),
        (1.19, 0.52, None),
        (-2.236, 0.117, 1.7725),
        (2.236, 0.15, None),
        (2.666, 0.353, 1.84666),  # 10
        (-11.097, d11, None),
        (0.0, 0.216, None),
        (3.563, 0.512, 1.58313),
        (-8.772, 0.029, None),
        (2.323, 0.548, 1.63854),  # 15
        (-9.751, 0.123, None),
        (7.535, 0.137, 1.76182),
        (1.626, d18, None),
        (3.356, 0.196, 1.51742),
        (9.402, 0.196, None),  # 20
        (6.363, 0.55, 1.51742),
        (-1.37, 0.117, 1.80518),
        (-2.593, 0.589, None),
        (0.0, 0.982, 1.51633),
        (0.0, d25, None),  # 25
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
