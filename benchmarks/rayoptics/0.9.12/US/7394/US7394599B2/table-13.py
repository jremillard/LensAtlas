"""Zoom projection lens, 13 elements, 15.92 to 30.85 mm, f/2.29 to 3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d11, d21, d25
    1: (1.28, 25.65, 34.0, 0.5029274),
    2: (5.11, 9.27, 46.55, 0.5064653),
    3: (1.04, 1.07, 58.82, 0.5083833),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-25.0855, 4.26023e-05, -8.71624e-08, 4.27111e-10, -1.00034e-12, 1.88512e-15),
    16: (-47.1663, 1.63948e-05, 7.99297e-08, -1.11084e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (217.308, 2.5, 1.48749),  # 1
        (-247.782, d2, None),
        (66.694, 2.0, 1.8061),
        (13.492, 5.11, None),
        (-58.379, 5.02, 1.6968),  # 5
        (44.696, 4.8, 1.69895),
        (-44.202, 2.07, None),
        (-14.497, 4.61, 1.8042),
        (-33.946, 0.2, None),
        (375.183, 2.67, 1.8061),  # 10
        (-60.404, d11, None),
        (30.076, 5.11, 1.64),
        (-79.689, 8.36, None),
        (-26.874, 1.0, 1.744),
        (26.703, 4.31, 1.51633),  # 15
        (-72.169, 0.2, None),
        (40.171, 7.04, 1.497),
        (-23.33, 3.83, None),
        (-469.497, 1.21, 1.8042),
        (21.489, 8.12, 1.48749),  # 20
        (-30.814, d21, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.63, None),
        (0.0, 3.0, 1.48745),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
