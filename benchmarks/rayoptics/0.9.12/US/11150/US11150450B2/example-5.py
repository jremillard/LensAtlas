"""Zoom lens, 17 elements, 19.046 to 268.996 mm, f/3.59 to 6.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.95  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d27, d30
    1: (1.873, 32.748, 1.576, 6.714, 1.955, 34.991247),
    2: (32.095, 8.247, 5.264, 3.025, 9.157, 57.871664),
    3: (71.816, 1.473, 6.058, 2.232, 1.983, 92.057399),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -2.3513e-05, -2.5817e-07, 1.7722e-09, -1.4504e-11, -8.8652e-14),
    15: (0.0, -6.4556e-06, -3.1166e-07, 3.0837e-09, -3.0365e-11, 0.0),
    22: (0.0, -8.0842e-06, 1.7449e-08, -6.3131e-10, 3.5034e-12, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d22, d27, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (86.112, 1.576, 1.84666),  # 1
        (62.133, 8.793, 1.48749),
        (714.022, 0.131, None),
        (76.398, 5.444, 1.48749),
        (352.463, d5, None),  # 5
        (69.152, 1.182, 1.8042),
        (15.685, 7.205, None),
        (-46.212, 1.182, 1.8042),
        (56.371, 1.969, None),
        (33.885, 4.462, 1.84666),  # 10
        (-53.509, 0.915, None),
        (-30.483, 1.182, 1.7725),
        (224.479, d13, None),
        (29.735, 3.32, 1.58313),
        (-465.847, 1.778, None),  # 15
        (0.0, 2.684, None),
        (49.974, 1.182, 1.84666),
        (23.841, 5.589, 1.497),
        (-33.7, d19, None),
        (-114.395, 1.182, 1.7725),  # 20
        (15.358, 3.653, 1.68893),
        (57.79, d22, None),
        (118.153, 3.282, 1.58913),
        (-32.113, 0.131, None),
        (29.147, 5.392, 1.54814),  # 25
        (-24.215, 1.313, 1.92119),
        (-155.747, d27, None),
        (556.685, 1.905, 1.84666),
        (-67.895, 1.182, 1.7725),
        (37.373, d30, None),  # 30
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
