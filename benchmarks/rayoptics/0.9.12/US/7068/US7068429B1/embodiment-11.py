"""Zoom lens, 12 elements, 6.35 to 17.93 mm, f/3.59 to 3.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d18, d21, d27
    1: (1.0, 10.16, 5.31, 1.8, 0.015244),
    2: (9.09, 2.07, 2.61, 4.49, 0.019365),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.43606, -0.00029137452, 2.838807e-06, 6.039058e-07, -5.0067059e-09),
    16: (-0.0014862, 0.00024237883, 7.5950315e-06, 2.7867242e-07, 1.0361911e-08),
    24: (-0.3524112, -8.3957568e-05, -1.551547e-06, -1.3059649e-07, 9.707939e-09),
    25: (-0.4335203, 0.00025267799, -2.9037997e-05, 2.8311357e-07, -2.4026743e-08),
}  # fmt: skip


def rows(d8, d13, d18, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (65.6507, 0.85, 1.92286),  # 1
        (17.8286, 2.18, None),
        (0.0, 11.0, 1.83481),
        (0.0, 0.1, None),
        (0.0, 2.5, 1.72916),  # 5
        (-33.2606, 0.1, None),
        (16.9131, 2.59, 1.72916),
        (-175.0817, d8, None),
        (-29.5927, 0.65, 1.72),
        (6.6302, 1.3, None),  # 10
        (-18.0172, 0.61, 1.51742),
        (6.604, 1.83, 1.84666),
        (39.3823, d13, None),
        (0.0, 0.5, None),
        (5.9414, 1.98, 1.50842),  # 15
        (-20.0056, 0.3, None),
        (8.7845, 0.6, 1.84666),
        (6.03, d18, None),
        (6.7866, 1.2, 1.92286),
        (4.1816, 2.56, 1.48749),  # 20
        (23.7796, d21, None),
        (25.7877, 1.51, 1.48749),
        (-24.7394, 1.5, None),
        (-5.7231, 0.8, 1.56865),
        (-8.7162, 2.56, None),  # 25
        (0.0, 1.0, 1.5168),
        (0.0, d27, None),  # 27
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
