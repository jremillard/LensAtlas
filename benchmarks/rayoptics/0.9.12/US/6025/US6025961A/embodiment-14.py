"""Zoom lens, 4 elements, 3.3 to 9.9 mm, f/2.19 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (6.652, 1.5, 3.637809),
    2: (2.938, 4.543, 3.637657),
    3: (0.8, 9.798, 3.637585),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0028118, -0.00013005, 0.0, 0.0),
    3: (0.0, -0.0033947, 0.00010681, 9.7935e-05, -9.4246e-06),
    4: (0.0, -0.0041942, 0.00037617, 0.0, 0.0),
    6: (0.0, -0.0015431, 3.1837e-05, -2.4072e-06, -4.2801e-07),
    8: (0.0, 0.0030909, 0.00048021, -8.2337e-05, 1.631e-05),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-1438.89, 1.5, 1.7725),  # 1
        (2.887, 1.78, None),
        (6.354, 1.84, 1.84666),
        (9.57, d4, None),
        (0.0, 0.2, None),  # 5
        (3.701, 4.83, 1.58913),
        (-4.91, 0.65, 1.84666),
        (-11.836, d8, None),
        (0.0, 2.85, 1.54426),
        (0.0, d10, None),  # 10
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
