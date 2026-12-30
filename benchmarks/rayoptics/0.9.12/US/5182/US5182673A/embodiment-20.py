"""Zoom lens, 9 elements, 36.5 to 102.001 mm, f/2.89 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (28.561, 7.111126),
    2: (11.198, 17.314),
    3: (0.8, 34.38692),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.613073, -8.17323e-06, -4.29432e-08, -5.82866e-11, -1.38686e-12),
    15: (-0.458536, -8.5713e-06, -3.91212e-08, 4.28736e-11, -6.47864e-13),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-93.133, 0.8, 1.863),  # 1
        (34.789, 2.409, None),
        (39.783, 3.158, 1.84666),
        (180.181, d4, None),
        (19.481, 4.699, 1.50378),  # 5
        (-141.457, 1.778, None),
        (0.0, 0.8, None),
        (21.745, 3.282, 1.51728),
        (-254.982, 0.475, None),
        (-64.863, 1.947, 1.883),  # 10
        (17.437, 5.949, 1.497),
        (-42.406, 16.689, None),
        (130.274, 2.069, 1.68893),
        (-264.196, 5.273, None),
        (-13.402, 0.8, 1.7725),  # 15
        (121.43, 4.311, 1.84666),
        (-55.099, d17, None),  # 17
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
