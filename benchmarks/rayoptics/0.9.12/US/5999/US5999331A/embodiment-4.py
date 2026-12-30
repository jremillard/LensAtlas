"""Zoom lens, 4 elements, 25.6 to 72.8 mm, f/5.85 to 10.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (12.011, 5.155864),
    2: (6.428, 18.784554),
    3: (1.961, 49.77498),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-11.763, -0.00030885, 1.0508e-05, -2.5631e-07, 7.8216e-09, -1.1942e-10, 0.0),
    2: (-0.80897, 0.00012722, 3.6466e-06, 1.4841e-09, 3.3726e-09, -8.9996e-11, 0.0),
    6: (38.444, 0.00011423, -3.3689e-06, 1.8268e-07, -3.6235e-09, 2.2505e-11, -4.421e-15),
    7: (1.406, -2.1402e-05, 1.9459e-06, -1.5108e-07, 3.3206e-09, -2.6933e-11, -9.4394e-14),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-17.025, 2.041, 1.84506),  # 1
        (-24.258, 4.5, None),
        (41.778, 3.0, 1.48749),
        (-11.134, 1.1, None),
        (0.0, d5, None),  # 5
        (-49.804, 3.35, 1.5251),
        (-15.556, 2.8, None),
        (-8.615, 0.8, 1.7725),
        (-75.03, d9, None),  # 9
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
