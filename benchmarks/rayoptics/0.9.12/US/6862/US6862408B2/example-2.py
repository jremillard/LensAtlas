"""Zoom lens, 9 elements, 4.443 to 12.964 mm, f/2.75 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (20.29, 0.19, 0.96),
    2: (9.89, 3.26, 1.27),
    3: (1.7, 11.18, 1.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.23, -0.000248383, -2.50032e-06, 1.41426e-13, -9.76753e-10),
    8: (0.001, -6.03222e-05, -1.53579e-07, -4.56287e-08, 8.0228e-10),
    17: (-0.001, -0.000618342, 7.82501e-07, -5.28304e-09, -5.11357e-16),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (45.674, 1.0, 1.72916),  # 1
        (16.27, 2.23, None),
        (53.871, 1.0, 1.7859),
        (6.933, 2.6, None),
        (14.477, 2.49, 1.84666),  # 5
        (75.13, d6, None),
        (0.0, 1.5, None),
        (22.339, 1.97, 1.8061),
        (-32.495, 0.1, None),
        (5.78, 2.43, 1.7859),  # 10
        (4646.777, 0.7, 1.84666),
        (4.287, 1.66, None),
        (-71.661, 1.52, 1.48749),
        (-16.125, d14, None),
        (30.255, 1.89, 1.48749),  # 15
        (224.778, d16, None),
        (-715.92, 2.46, 1.48749),
        (-9.321, 1.0, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.44, 1.54771),  # 20
        (0.0, 0.5, None),
        (0.0, 0.7, 1.51633),
        (0.0, 1.2, None),  # 23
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
