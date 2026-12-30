"""Zoom lens, 7 elements, 28.8 to 77.6 mm, f/4.2 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d15
    1: (34.3389, 0.0, 49.4333),
    2: (11.8219, 10.0, 59.6988),
    3: (0.9423, 15.0, 81.0821),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.427, -1.2737e-06, -4.4756e-09, -6.8479e-12, -1.3969e-14),
}  # fmt: skip


def rows(d6, d14, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (62.15, 1.7, 1.80411),  # 1
        (25.427, 4.0, None),
        (69.09, 1.7, 1.86994),
        (21.532, 5.88, None),
        (29.439, 3.7, 1.80458),  # 5
        (79.654, d6, None),
        (102.179, 2.5, 1.51454),
        (-92.066, 0.1, None),
        (21.269, 4.0, 1.6516),
        (203.932, 5.7, None),  # 10
        (-42.892, 5.0, 1.80458),
        (21.795, 1.0, None),
        (45.486, 4.0, 1.62588),
        (-24.299, d14, None),
        (0.0, d15, None),  # 15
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
