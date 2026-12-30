"""Zoom lens, 7 elements, 39.133 to 101.742 mm, f/4.6 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (16.51, 7.277301),
    2: (7.86, 31.997874),
    3: (2.5, 71.823822),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.85517, -5.32884e-06, 5.51716e-08, -6.57451e-10, 4.62473e-12),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (17.895, 2.06, 1.60342),  # 1
        (36.725, 2.06, None),
        (-15.791, 1.5, 1.883),
        (21.788, 5.0, 1.58913),
        (-16.774, 0.36, None),  # 5
        (51.723, 3.38, 1.58913),
        (-21.733, 0.5, None),
        (0.0, d8, None),
        (-59.436, 2.86, 1.702),
        (-21.012, 2.61, None),  # 10
        (-18.787, 1.5, 1.7725),
        (-789.791, 3.62, None),
        (-17.054, 1.8, 1.48749),
        (-41.127, d14, None),  # 14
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
