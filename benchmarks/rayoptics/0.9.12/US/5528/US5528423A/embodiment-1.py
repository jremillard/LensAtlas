"""Zoom lens, 15 elements, 24.7 to 82.5 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d22, d28
    1: (1.7, 12.153, 5.5, 36.98455),
    2: (18.237, 4.736, 1.9, 52.497964),
    3: (28.537, 0.8, 0.9, 64.929593),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.286281e-05, -3.790939e-08, 4.108901e-10, -2.502997e-12, 6.666279e-15),
    25: (0.0, -3.808081e-05, -3.036633e-08, -4.328021e-10, 2.723891e-13, 1.121666e-14),
}  # fmt: skip


def rows(d5, d14, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (200.331, 2.0, 1.8335),  # 1
        (87.0, 5.8, 1.618),
        (-881.632, 0.1, None),
        (41.342, 5.3, 1.6968),
        (89.225, d5, None),  # 5
        (89.225, 1.2, 1.85),
        (14.021, 5.529, None),
        (-45.837, 2.5, 1.67339),
        (-20.0, 1.047, 1.7725),
        (32.707, 0.291, None),  # 10
        (27.191, 3.829, 1.75),
        (-45.555, 1.77, None),
        (-17.951, 1.067, 1.7545),
        (-32.035, d14, None),
        (0.0, 1.0, None),  # 15
        (39.112, 2.5, 1.51728),
        (809.822, 0.12, None),
        (32.542, 4.5, 1.51728),
        (-32.0, 1.2, 1.75),
        (-49.976, 2.4, None),  # 20
        (-20.751, 1.3, 1.84666),
        (-27.418, d22, None),
        (29.615, 5.0, 1.5168),
        (-35.009, 4.0, None),
        (983.574, 1.2, 1.80741),  # 25
        (34.487, 2.5, None),
        (-85.278, 2.5, 1.618),
        (-54.099, d28, None),  # 28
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
