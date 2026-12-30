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
    1: (13.28892,),
    2: (15.35401,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (6711.836, 0.0003329, -0.0002179, 3.777e-05, -2.389e-06),
    13: (-0.04241, -1.003e-05, -1.469e-05, 6.892e-07, -2.017e-08),
}  # fmt: skip


def rows(d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (9.584, 1.431, 1.88066),  # 1
        (15.326, 0.98, None),
        (-25.645, 2.448, 1.847),
        (30.168, 0.776, None),
        (23.579, 1.307, 1.88299),  # 5
        (-26.046, 0.5, None),
        (0.0, 0.5, None),
        (0.0, 1.037, None),
        (-32.122, 1.259, 1.88033),
        (-8.697, 0.1, None),  # 10
        (-9.551, 0.8, 1.585),
        (237.836, 3.138, None),
        (-6.098, 2.0, 1.49154),
        (-8.962, d14, None),  # 14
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
