"""Zoom lens, 9 elements, 5.963 to 17.92 mm, f/2.83 to 3.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d10, d11, d14, d17, d21
    1: (12.07, 1.65, 1.43, 5.7, 4.24, 1.34),
    2: (3.24, 10.49, 2.38, 6.73, 2.26, 1.24),
    3: (0.8, 12.92, 7.19, 2.99, 1.19, 1.15),
}

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, 2.33447e-05, 9.26176e-07),
    8: (0.0, -9.4123e-05, -8.5174e-07),
    15: (0.0, -0.00018705, -7.75271e-05),
    17: (0.0, 0.000613858, -4.72544e-05),
}  # fmt: skip


def rows(d7, d10, d11, d14, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (23.87, 1.1, 1.72916),  # 1
        (10.163, 3.4, None),
        (0.0, 12.5, 1.8061),
        (0.0, 0.4, None),
        (65.968, 2.2, 1.8061),  # 5
        (34.34, 0.7, 1.497),
        (16.507, d7, None),
        (12.709, 3.5, 1.691),
        (-12.0, 0.7, 1.84666),
        (-19.22, d10, None),  # 10
        (0.0, d11, None),
        (-11.798, 0.7, 1.51823),
        (9.026, 1.6, 1.816),
        (28.27, d14, None),
        (17.528, 3.5, 1.43875),  # 15
        (-6.2, 0.35, 1.42001),
        (-7.105, d17, None),
        (0.0, 1.44, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.6, 1.51633),  # 20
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
