"""Zoom lens, 8 elements, 28.84 to 135.8 mm, f/4.6 to 13.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14, d16
    1: (1.75, 3.0, 13.96, 5.98657),
    2: (26.34, 12.74, 2.0, 66.80369),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (11.677, -0.00013037, -2.1288e-06, 9.885e-08, -3.4649e-09),
    14: (0.0, 7.116e-05, 2.7998e-07, -3.9509e-09, 2.2035e-10),
    16: (0.0, -7.1277e-05, 2.2242e-07, -7.1353e-10, 7.2242e-13),
}  # fmt: skip


def rows(d4, d10, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-143.524, 1.2, 1.64782),  # 1
        (18.666, 0.62, None),
        (19.553, 4.14, 1.64957),
        (-86.519, d4, None),
        (-141.63, 1.0, 1.881),  # 5
        (30.085, 1.8, 1.847),
        (227.813, 1.58, None),
        (15.708, 2.15, 1.59073),
        (149.99, 0.59, None),
        (0.0, d10, None),  # 10
        (-33.937, 1.0, 1.85167),
        (62.519, 2.04, None),
        (51.161, 5.0, 1.487),
        (-9.26, d14, None),
        (-12.886, 1.75, 1.69394),  # 15
        (100.387, d16, None),  # 16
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
print(json.dumps(out))
