"""Projection zoom lens, 15 elements, 1 to 1.25 mm, f/1.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d10, d13, d15, d26, d30
    1: (0.675, 1.296, 0.325, 0.47, 0.025, -0.0003162309),
    2: (0.471, 1.171, 0.522, 0.258, 0.368, -0.0004463484),
    3: (0.375, 1.114, 0.656, 0.105, 0.539, 0.0002389062),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    3: (0.0, -0.07535, 0.33681, -0.115, -0.12621, 0.07248, 0.0714, -0.04014, -0.03523, 0.0328, -0.00751),
    4: (1.84986, -0.06234, 0.27947, 0.04947, -0.35437, 0.22443, 0.03981, -0.04125, -0.02801, 0.01561, -0.00103),
}  # fmt: skip


def rows(d8, d10, d13, d15, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (2.731, 0.184, 1.8052),  # 1
        (1.713, 0.428, None),
        (0.0, 0.255, 1.491),
        (5.766, 0.189, None),
        (2.331, 0.153, 1.618),  # 5
        (1.356, 0.806, None),
        (-2.38, 0.092, 1.497),
        (4.188, d8, None),
        (22.305, 0.445, 1.804),
        (-2.886, d10, None),  # 10
        (2.856, 0.716, 1.5955),
        (-1.606, 0.1, 1.8467),
        (-2.495, d13, None),
        (-2.712, 0.102, 1.5174),
        (2.579, d15, None),  # 15
        (1.709, 0.511, 1.6129),
        (-3.235, 0.05, None),
        (-9.712, 0.068, 1.8061),
        (1.491, 0.083, None),
        (3.173, 0.254, 1.6204),  # 20
        (-2.927, 0.196, None),
        (-1.103, 0.077, 1.8),
        (2.271, 0.466, 1.497),
        (-1.63, 0.168, None),
        (7.524, 0.537, 1.497),  # 25
        (-1.748, d26, None),
        (4.37, 0.272, 1.7432),
        (-12.74, 0.936, None),
        (0.0, 1.528, 1.5163),
        (0.0, d30, None),  # 30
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
