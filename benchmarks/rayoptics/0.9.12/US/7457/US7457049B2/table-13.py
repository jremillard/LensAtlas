"""Zoom lens, 18 elements, 18.602 to 193.945 mm, f/3.61 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d22, d32, d34
    1: (2.376, 23.912, 7.504, 34.411, 2.1301),
    2: (29.289, 10.05, 2.916, 61.254, 2.14124),
    3: (53.248, 1.0, 1.6, 75.899, 2.13675),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, 2.06855e-05, -5.38985e-08, 1.95853e-10, -2.96967e-13),
    16: (-1.0, 3.41143e-06, -1.49099e-07, 2.45487e-09, -1.38191e-11),
    23: (-1.0, -2.79691e-05, 6.98254e-08, -5.05665e-10, 1.45373e-12),
}  # fmt: skip


def rows(d5, d14, d22, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (111.458, 1.3, 1.84666),  # 1
        (64.301, 7.46, 1.497),
        (-943.418, 0.1, None),
        (58.051, 5.52, 1.72916),
        (173.39, d5, None),  # 5
        (207.725, 0.02, 1.5361),
        (94.222, 1.0, 1.835),
        (13.999, 6.61, None),
        (-31.219, 1.0, 1.8042),
        (39.255, 0.1, None),  # 10
        (30.356, 5.13, 1.84666),
        (-30.356, 1.73, None),
        (-19.325, 1.0, 1.7725),
        (-60.302, d14, None),
        (0.0, 0.6, None),  # 15
        (39.252, 0.2, 1.5361),
        (49.693, 3.13, 1.497),
        (-80.102, 0.1, None),
        (23.346, 4.93, 1.48749),
        (-34.273, 0.69, None),  # 20
        (-30.598, 1.0, 1.834),
        (72.621, d22, None),
        (35.402, 0.2, 1.5361),
        (50.956, 4.01, 1.57099),
        (-33.91, 0.1, None),  # 25
        (87.874, 2.88, 1.54814),
        (-76.004, 1.24, None),
        (-171.585, 1.0, 1.834),
        (22.76, 1.59, None),
        (120.663, 4.58, 1.54814),  # 30
        (-20.146, 1.0, 1.69895),
        (-37.636, d32, None),
        (4.0, 1.5168, None),
        (0.0, d34, None),  # 34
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
