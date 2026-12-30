"""Zoom lens, 7 elements, 4.5 to 13.5 mm, f/2.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d12, d14, d20
    1: (13.21458, 1.99998, 0.66093, 0.5203396),
    2: (6.00621, 5.88825, 0.43631, 0.4972991),
    3: (1.51417, 11.91608, 0.48, 0.5150424),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.00048156, -5.8117e-06, 3.8921e-07, 2.1239e-08),
    14: (0.0, 0.001327, -6.0317e-05, 3.8903e-06, -8.4104e-08),
}  # fmt: skip


def rows(d6, d12, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (13.8543, 1.0, 1.79952),  # 1
        (6.1958, 3.4996, None),
        (-171.9549, 0.9, 1.7725),
        (16.0002, 0.2, None),
        (8.3659, 2.1, 1.84666),  # 5
        (14.3488, d6, None),
        (0.0, 1.0, None),
        (13.2553, 2.4895, 1.58913),
        (-11.7815, 0.3, None),
        (3.9752, 2.0, 1.72916),  # 10
        (8.1724, 0.5, 1.80518),
        (2.7681, d12, None),
        (-33.8473, 2.6465, 1.58913),
        (-6.2193, d14, None),
        (0.0, 0.8, 1.51633),  # 15
        (0.0, 1.0, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 1.2, None),
        (0.0, d20, None),  # 20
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
