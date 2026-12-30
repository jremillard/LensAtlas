"""Zoom lens, 9 elements, 4.15403 to 11.13572 mm, f/2.86 to 4.3811. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.21  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16, d21
    1: (0.93833, 7.00187, 7.27169, 2.40541, 1.93613, 1.03),
    2: (4.43272, 3.49024, 5.3529, 4.35549, 1.92168, 1.03),
    3: (6.44034, 1.54359, 1.58245, 7.96689, 2.02092, 1.03),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00092025, -1.0055e-05, 1.0318e-07),
    3: (0.0, -0.00042567, 1.3244e-06, 2.1981e-08),
    5: (0.0, 0.0012947, 2.0949e-05, -1.0244e-06),
    6: (0.0, 0.00029049, 4.8291e-05, -2.0307e-06),
    10: (0.0, -0.00098018, -2.1688e-05, 4.902e-07),
    12: (0.0, 0.00030365, 2.885e-05, 7.8412e-07),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-8.6616, 8.365, 1.84666),  # 1
        (0.0, 0.15, None),
        (11.3272, 2.5, 1.834),
        (-28.0035, d4, None),
        (-6.9944, 0.8, 1.7432),  # 5
        (10.3245, 0.3, None),
        (23.3243, 1.4, 1.84666),
        (-22.7503, d8, None),
        (0.0, d9, None),
        (10.6499, 3.9944, 1.6935),  # 10
        (-8.5314, 0.15, None),
        (10.1912, 2.3583, 1.58913),
        (-65.3236, 0.7, 1.84666),
        (4.5704, d14, None),
        (9.8095, 2.0, 1.48749),  # 15
        (-17.4974, d16, None),
        (61.3735, 1.1, 1.68893),
        (0.0, 0.1, 1.51633),
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, d21, None),  # 21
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
