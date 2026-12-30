"""Zoom lens, 11 elements, 6.35 to 17.94 mm, f/3.6 to 3.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d18, d21, d25
    1: (1.0, 10.0, 5.31, 2.63, 0.000966),
    2: (8.82, 2.18, 2.53, 5.41, -0.000379),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.4297955, -0.00023539724, 1.6903292e-06, 6.1118535e-07, -5.2310178e-09),
    16: (0.0011593, 0.00015094537, 6.8862656e-06, 2.6514713e-07, 1.0489364e-08),
    22: (0.0661117, -1.6216354e-05, -1.0893213e-05, -3.966934e-07, 9.9528493e-09),
    23: (-0.4461051, 0.00056572346, -2.4120213e-05, 3.5330598e-07, -1.9060788e-08),
}  # fmt: skip


def rows(d8, d13, d18, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (92.528, 0.85, 1.92286),  # 1
        (19.5718, 2.06, None),
        (0.0, 11.0, 1.83481),
        (0.0, 0.1, None),
        (0.0, 2.5, 1.72916),  # 5
        (-30.0618, 0.1, None),
        (16.0448, 2.57, 1.72916),
        (9606.2976, d8, None),
        (-26.5556, 0.6, 1.6393),
        (6.0137, 1.4, None),  # 10
        (-18.0172, 0.61, 1.51742),
        (6.1246, 1.85, 1.84666),
        (26.0678, d13, None),
        (0.0, 0.5, None),
        (6.3267, 1.88, 1.56865),  # 15
        (-28.5865, 0.3, None),
        (7.7735, 0.6, 1.84666),
        (5.5358, d18, None),
        (8.0155, 0.9, 1.92286),
        (5.0, 2.57, 1.48749),  # 20
        (206.8109, d21, None),
        (-1669.297, 1.24, 1.50842),
        (-48.5474, 4.96, None),
        (0.0, 1.0, 1.5168),
        (0.0, d25, None),  # 25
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
