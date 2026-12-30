"""Zoom lens, 13 elements, 5.983 to 70.898 mm, f/2.861 to 2.863. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d18, d22, d24
    1: (0.7, 35.55, 10.433, 2.0, 3.554677),
    2: (27.515, 8.735, 5.047, 7.387, 3.552597),
    3: (34.15, 2.1, 8.887, 3.546, 3.553703),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    12: (0.0, -8.67123e-05, 5.17987e-08, -3.70414e-08, 1.19723e-09, -2.55646e-11, 2.53818e-13, -1.05602e-15),
    14: (-0.00946916, -0.000134448, -5.79975e-06, 1.8509e-07, -1.11735e-08, 9.31161e-11, 2.89462e-12, -1.22091e-13),
    15: (-40.3704, -0.000294271, -8.30678e-07, 1.51931e-08, -4.65896e-09, 0.0, 0.0, 0.0),
    22: (0.0, 8.92187e-05, -1.45953e-06, 2.94214e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (75.631, 1.5, 1.84666),  # 1
        (41.383, 7.8, 1.497),
        (-186.83, 0.15, None),
        (34.011, 4.7, 1.7725),
        (78.408, d5, None),  # 5
        (78.408, 0.7, 1.835),
        (7.855, 4.8, None),
        (-29.0, 0.7, 1.6968),
        (-500.0, 0.26, None),
        (33.554, 2.8, 1.84666),  # 10
        (-27.693, 1.25, 1.60602),
        (43.0, d12, None),
        (0.0, 1.7, None),
        (17.33, 2.45, 1.66547),
        (-28.904, 4.56, None),  # 15
        (15.12, 1.8, 1.60311),
        (-700.0, 0.7, 1.84666),
        (10.423, d18, None),
        (14.936, 2.45, 1.6968),
        (-33.339, 1.2, 1.835),  # 20
        (500.0, 2.0, 1.5145),
        (-50.0, d22, None),
        (0.0, 2.7, 1.51633),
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
