"""Camera lens with an inserted wide-angle converter, 24.7 mm f/8.2, f/8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14
    1: (12.34055,),
    2: (14.41029,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (2178.0, 0.0001738, -0.000158, 2.535e-05, -1.619e-06),
    13: (-0.2065, -0.0001214, -1.374e-05, 7.152e-07, -2.525e-08),
}  # fmt: skip


def rows(d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (9.126, 1.616, 1.734),  # 1
        (16.489, 1.04, None),
        (-21.617, 0.815, 1.84666),
        (95.464, 1.489, None),
        (28.794, 1.69, 1.8045),  # 5
        (-23.816, 0.5, None),
        (0.0, 0.5, None),
        (0.0, 0.928, None),
        (-34.15, 1.258, 1.883),
        (-8.641, 0.1, None),  # 10
        (-9.511, 0.8, 1.585),
        (138.527, 3.212, None),
        (-5.723, 1.678, 1.49154),
        (-9.546, d14, None),  # 14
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
print(json.dumps(out))
