"""Zoom lens, 6 elements, 4.01 to 11.43 mm, f/2.86 to 5.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.2  # no value depends on it

POSITIONS = {  # d4, d6, d10, d12
    1: (1.2, 7.4, 2.6, 1.63),
    2: (2.65, 3.19, 5.67, 1.32),
    3: (1.2, 0.5, 10.03, 1.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0008682, 3.877e-05, -2.59e-06, 7.857e-08),
    4: (0.0, 0.0005137, -8.325e-06, 5.725e-06, -2.963e-07),
    5: (0.0, 0.0005465, -4.948e-05, 1.7e-05, -1.474e-06),
    7: (0.0, -0.002209, -8.327e-05, -4.006e-05, -4.903e-06),
    8: (0.0, 0.00677, -0.0008545, 1.082e-05, 0.0),
    10: (0.0, -0.005877, 0.000752, 0.001198, -0.0004978),
    12: (0.0, 0.008163, 0.0004527, -0.0001015, 1.039e-05),
}  # fmt: skip


def rows(d4, d6, d10, d12):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-6.936, 5.7, 1.834),  # 1
        (0.0, 0.2, None),
        (24.198, 1.25, 1.583),
        (-10.741, d4, None),
        (-7.53, 0.5, 1.53),  # 5
        (-92.513, d6, None),
        (3.452, 1.6, 1.743),
        (-6.674, 0.38, None),
        (97.096, 1.4, 1.821),
        (2.247, d10, None),  # 10
        (-17.293, 1.64, 1.53),
        (-3.147, d12, None),
        (0.0, 0.5, 1.517),
        (0.0, 0.5, None),  # 14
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
