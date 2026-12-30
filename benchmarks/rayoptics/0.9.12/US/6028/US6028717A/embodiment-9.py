"""Zoom lens, 6 elements, 3.3 to 26.4 mm, f/4.1 to 5.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.16  # no value depends on it

POSITIONS = {  # d3, d7, d12, d14
    1: (1.173, 6.132, 2.2, 1.874759),
    2: (5.4, 2.254, 6.278, 1.877927),
    3: (12.287, 0.501, 9.031, 1.885414),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 0.0049606, -0.0018679, 0.00018135, 2.5065e-05, -3.4002e-06),
    5: (0.0, -0.0053884, -0.0012523, -0.0016825, 0.0002551, 1.2877e-05),
    9: (0.0, -0.007409, 0.0036776, -0.0045738, 0.0017594, -0.00028578),
    11: (0.0, 0.012523, 0.00065982, -0.00057961, -0.00024606, 9.9508e-05),
    12: (0.0, 0.029975, 0.010943, -0.0053112, 0.0022484, 9.4187e-05),
}  # fmt: skip


def rows(d3, d7, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (12.643, 0.6, 1.84666),  # 1
        (7.356, 2.4, 1.70154),
        (100.461, d3, None),
        (-20.857, 0.5, 1.7545),
        (2.062, 1.34, None),  # 5
        (3.947, 1.2, 1.7985),
        (6.089, d7, None),
        (0.0, 0.4, None),
        (2.02, 1.6, 1.48749),
        (-10.684, 0.1, None),  # 10
        (-32.168, 0.63, 1.84666),
        (9.493, d12, None),
        (0.0, 4.0, 1.5168),
        (0.0, d14, None),  # 14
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
