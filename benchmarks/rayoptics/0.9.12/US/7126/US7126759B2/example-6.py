"""Zoom lens, 14 elements, 17.55 to 52.7 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.88  # no value depends on it

POSITIONS = {  # d5, d12, d18, d25
    1: (42.2941, 1.35, 15.7033, 38.60001),
    2: (13.0696, 15.1839, 9.6663, 42.64973),
    3: (1.75, 26.0509, 3.4291, 51.97335),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 4.1426e-06, -6.8157e-10, 1.4532e-11, -2.6621e-14, 1.9986e-17),
    6: (0.0, -1.8081e-06, 6.1913e-10, 1.3776e-12, 0.0, 0.0),
    11: (0.0, 1.8937e-06, -1.4658e-10, 6.8113e-13, -1.8085e-15, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (77.9118, 2.5, 1.744429),  # 1
        (23.9592, 22.1602, None),
        (-70.9994, 1.3, 1.49782),
        (70.5855, 4.0, 1.80518),
        (237.2767, d5, None),  # 5
        (120.3497, 5.0, 1.6779),
        (-95.2433, 0.1, None),
        (75.8194, 1.0, 1.84666),
        (28.77, 5.37, 1.618),
        (219.8396, 5.3096, None),  # 10
        (49.5255, 5.2968, 1.744429),
        (-452.9605, d12, None),
        (0.0, 1.2, None),
        (271.7867, 3.9927, 1.84666),
        (-24.9597, 1.0, 1.804),  # 15
        (121.7054, 1.9, None),
        (-34.9526, 1.0, 1.804),
        (90.351, d18, None),
        (-334.0058, 5.0, 1.56907),
        (-29.0821, 0.1, None),  # 20
        (105.5941, 3.3136, 1.56907),
        (-70.6726, 0.1, None),
        (53.5984, 4.8476, 1.48749),
        (-33.5783, 1.0, 1.84666),
        (910.5357, d25, None),  # 25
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
