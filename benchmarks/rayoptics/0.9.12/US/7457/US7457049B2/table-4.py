"""Zoom lens, 17 elements, 18.599 to 193.962 mm, f/3.61 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d22, d31, d33
    1: (2.515, 26.99, 7.716, 34.4, 2.11655),
    2: (30.107, 10.923, 2.772, 61.69, 2.12468),
    3: (56.056, 1.0, 1.6, 76.538, 2.12611),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, 1.88758e-05, -4.5167e-08, 1.61416e-10, -1.44849e-13),
    16: (-1.0, 2.92148e-06, -1.27437e-07, 2.17029e-09, -1.22897e-11),
    23: (-1.0, -2.85933e-05, 3.00245e-08, 1.02213e-11, -9.76324e-13),
}  # fmt: skip


def rows(d5, d14, d22, d31, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (103.514, 1.3, 1.84666),  # 1
        (63.226, 7.1, 1.497),
        (2650.078, 0.1, None),
        (63.216, 5.35, 1.72916),
        (208.604, d5, None),  # 5
        (156.037, 0.02, 1.5361),
        (83.049, 1.0, 1.835),
        (14.093, 6.62, None),
        (-31.291, 1.0, 1.8042),
        (45.045, 0.1, None),  # 10
        (32.289, 4.91, 1.84666),
        (-32.289, 1.29, None),
        (-19.978, 1.0, 1.7725),
        (-53.299, d14, None),
        (0.0, 0.6, None),  # 15
        (37.477, 0.2, 1.5361),
        (46.674, 3.27, 1.497),
        (-77.808, 0.1, None),
        (21.948, 5.41, 1.48749),
        (-29.775, 0.67, None),  # 20
        (-28.54, 1.0, 1.834),
        (63.945, d22, None),
        (40.092, 0.03, 1.5361),
        (49.878, 3.94, 1.54072),
        (-36.201, 0.1, None),  # 25
        (84.39, 3.04, 1.51742),
        (-63.425, 0.56, None),
        (-163.676, 1.0, 1.834),
        (24.273, 1.76, None),
        (329.972, 3.34, 1.5168),  # 30
        (-37.663, d31, None),
        (4.0, 1.5168, None),
        (0.0, d33, None),  # 33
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
