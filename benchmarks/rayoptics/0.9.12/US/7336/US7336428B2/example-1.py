"""Zoom lens, 8 elements, 3.991 to 18.189 mm, f/2.8 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.2  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (26.79, 5.33, 2.41),
    2: (9.98, 12.9, 2.2),
    3: (2.08, 28.33, 1.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.076, 6.45927e-05, 6.49359e-06, -8.75295e-08, 3.45632e-10),
    4: (-0.123, -0.000245406, 6.68743e-06, -1.43236e-07, -2.58394e-10),
    8: (-2.842, 5.45802e-05, -8.40498e-07, 3.93728e-08, -8.90443e-10),
    15: (17.207, -0.000408931, 3.36877e-05, -1.34835e-06, 1.83688e-08),
    16: (-5.667, -0.000268421, 8.59656e-05, -4.00016e-06, 9.20195e-08),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (120.49, 1.31, 1.7725),  # 1
        (8.803, 2.41, None),
        (18.045, 1.43, 1.7433),
        (8.094, 3.05, None),
        (14.99, 2.92, 1.84666),  # 5
        (40.52, d6, None),
        (0.0, 0.5, None),
        (14.36, 1.96, 1.7433),
        (-331.278, 0.37, None),
        (12.927, 3.5, 1.7725),  # 10
        (115.263, 2.37, 1.84666),
        (7.486, 0.69, None),
        (33.417, 1.95, 1.48749),
        (-13.786, d14, None),
        (21.995, 2.97, 1.497),  # 15
        (-21.106, d16, None),
        (0.0, 0.76, 1.54771),
        (0.0, 0.44, None),
        (0.0, 0.4, 1.51633),
        (0.0, 0.6, None),  # 20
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
