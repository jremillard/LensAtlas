"""Zoom lens for video cameras, 11 elements, 3.6 to 80.96 mm, f/1.65 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d13, d18, d24
    1: (0.7, 20.34, 9.65, 3.094401),
    2: (12.07, 8.98, 4.81, 7.927999),
    3: (19.34, 1.71, 11.19, 1.51631),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-5.05661, 0.00105132, -3.01859e-05, 8.62996e-07, -1.06064e-08),
    16: (-3.21159, 0.000300621, -1.04283e-05, 5.07044e-07, -8.77225e-09),
}  # fmt: skip


def rows(d5, d13, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (43.27, 1.1, 1.84666),  # 1
        (20.378, 4.8, 1.696797),
        (1106.334, 0.15, None),
        (20.679, 2.6, 1.772499),
        (51.393, d5, None),  # 5
        (19.78, 0.7, 1.882997),
        (4.567, 2.81, None),
        (-14.203, 0.6, 1.834807),
        (24.982, 0.2, None),
        (8.742, 2.6, 1.84666),  # 10
        (-13.932, 0.23, None),
        (-9.428, 0.6, 1.804),
        (23.567, d13, None),
        (0.0, 0.7, None),
        (8.168, 3.72, 1.583126),  # 15
        (-23.701, 0.15, None),
        (11.589, 0.7, 1.84666),
        (7.067, d18, None),
        (12.208, 3.0, 1.51633),
        (-6.973, 0.6, 1.805181),  # 20
        (-12.592, 2.71, None),
        (0.0, 4.0, 1.51633),
        (0.0, 0.0, None),
        (0.0, d24, None),  # 24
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
