"""Zoom lens, 5 elements, 22.7 to 63.7 mm, f/5.9 to 11.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (2.116, 7.799, 6.999927),
    2: (6.392, 3.522, 22.365983),
    3: (8.235, 1.68, 38.383092),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (0.0, -0.00012978342, -0.0004147128, 7.7000656e-05, -1.051608e-05, 5.9325135e-07, 0.0, 0.0),
    7: (0.0, 0.0014572946, -0.00050315764, 9.5901632e-05, -1.1355048e-05, 5.4115815e-07, 0.0, 0.0),
    10: (-13.8046, -0.0019371648, 6.5751863e-05, -2.0152916e-06, 4.8889278e-08, -8.0470695e-10, 6.9053297e-12, -1.6614854e-14),
    11: (0.0, -0.00044267709, 4.56602e-06, 1.0205225e-07, -4.5404241e-09, 6.9791627e-11, -5.1020971e-13, 1.4845885e-15),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-38.0, 1.0, 1.84666),  # 1
        (-90.372, 0.1, None),
        (9.689, 2.067, 1.48749),
        (30.829, d4, None),
        (0.0, 1.3, None),  # 5
        (43.478, 1.05, 1.522),
        (43.142, 1.3, None),
        (-9.8, 2.3, 1.6779),
        (-5.806, d9, None),
        (-9.683, 1.1, 1.522),  # 10
        (29.476, d11, None),  # 11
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
