"""Zoom lens, 4 elements, 5.484 to 16.5 mm, f/2.84 to 4.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d10
    1: (19.39, 6.84),
    2: (9.05, 9.9),
    3: (2.9, 15.36),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00077001, -1.156894e-05, 9.34888e-08),
    2: (0.0, -0.00015782, 5.8459e-05, -2.50813e-06),
    3: (0.0, -0.000983337, 4.53271e-05, -5.50922e-07),
    4: (0.0, -0.000378733, -7.08997e-06, 1.63277e-07),
    6: (0.0, -0.00113708, -3.62429e-05, -1.26007e-05),
    7: (0.0, 0.00150876, -0.000475141, 2.46413e-05),
    8: (0.0, 0.0078632, -0.000405987, 2.42457e-05),
    9: (0.0, 0.00922752, 9.75655e-05, 3.39493e-05),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-285.835, 1.2, 1.883),  # 1
        (5.867, 1.82, None),
        (8.501, 1.9, 1.84666),
        (22.434, d4, None),
        (0.0, -0.85, None),  # 5
        (4.202, 3.05, 1.497),
        (-16.394, 0.1, None),
        (-59.287, 0.8, 1.84666),
        (17.675, 1.2, None),
        (0.0, d10, None),  # 10
        (0.0, 1.44, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.0, None),  # 14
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
