"""Camera lens, 10 elements, 35.14 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d15
    1: (2.85, 15.75),
    2: (16.19, 2.41),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -1.48394e-05, -2.45021e-08, -8.0903e-12),
    10: (0.0, 1.43684e-05, -1.0178e-08, 0.0),
}  # fmt: skip


def rows(d11, d15):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (25.024, 3.34, 1.85478),  # 1
        (215.666, 0.9, 1.53775),
        (9.448, 8.38, None),
        (-93.499, 1.81, 1.7725),
        (-32.555, 4.15, None),  # 5
        (-16.325, 0.81, 1.85478),
        (44.167, 4.59, 1.62299),
        (-21.723, 0.15, None),
        (65.204, 4.76, 1.76802),
        (-17.392, 0.5, None),  # 10
        (0.0, d11, None),
        (-171.676, 1.37, 1.95906),
        (-45.565, 0.5, 1.7495),
        (21.599, 5.87, None),
        (0.0, d15, None),  # 15
        (68.834, 1.0, 1.72916),
        (30.368, 7.59, 1.58913),
        (-35.497, 34.2, None),  # 18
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
