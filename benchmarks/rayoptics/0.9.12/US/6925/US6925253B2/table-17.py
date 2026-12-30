"""Zoom lens for a digital still camera, 5.1-15.3 mm, f/2.75-4.77, table 17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (19.218, 2.763, 1.99, 1.870226),
    2: (8.221, 7.191, 1.99, 1.871522),
    3: (1.873, 14.86, 1.99, 1.873931),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.390916, -0.000333119, -7.91113e-06, 2.10942e-07, -1.05499e-08),
    8: (-0.0946819, -0.000182568, -1.25225e-06, -3.68305e-08, -1.18383e-09),
    13: (0.0, -0.000599418, -2.53415e-05, -1.58225e-07, -1.36821e-07),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (15.549, 1.03, 1.7725),  # 1
        (5.881, 2.178, None),
        (37.79, 1.04, 1.60602),
        (9.029, 2.278, None),
        (13.155, 1.92, 1.74077),  # 5
        (54.94, d6, None),
        (0.0, 0.896, None),
        (6.805, 2.17, 1.60602),
        (0.0, 0.962, None),
        (11.672, 1.92, 1.6968),  # 10
        (159.321, 0.89, 1.80518),
        (5.773, 0.677, None),
        (15.441, 2.0, 1.60602),
        (-157.952, d14, None),
        (33.561, 1.53, 1.5168),  # 15
        (-33.561, d16, None),
        (0.0, 3.37, 1.5168),
        (0.0, d18, None),  # 18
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
