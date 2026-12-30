"""Zoom lens, 9 elements, 28.50 to 138.00 mm, f/5.3 to 12.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16
    1: (1.88, 3.6, 12.06, 8.311145),
    2: (9.44, 3.6, 2.85, 43.105001),
    3: (15.1, 0.3, 6.21, 37.517958),
    4: (15.59, 0.3, 3.48, 67.965905),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 3.0189e-05, 3.6711e-07, -4.2456e-09),
    10: (0.0, 0.00015502, 1.0025e-06, -1.0973e-08),
    13: (0.0, 5.1569e-05, 9.4227e-07, 7.6974e-09),
    14: (0.0, -1.9688e-05, 1.1413e-06, 6.0275e-09),
}  # fmt: skip


def rows(d4, d7, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-32.378, 1.2, 1.84666),  # 1
        (-58.898, 0.1, None),
        (40.369, 2.8, 1.618),
        (-53.821, d4, None),
        (-17.75, 1.2, 1.804),  # 5
        (10.593, 2.99, 1.78472),
        (42.692, d7, None),
        (10.938, 1.2, 1.84666),
        (7.588, 3.8, 1.6097),
        (-246.158, 0.2, None),  # 10
        (55.976, 2.27, 1.51633),
        (-22.315, d12, None),
        (-72.551, 2.6, 1.68893),
        (-21.066, 3.05, None),
        (-9.828, 1.4, 1.72916),  # 15
        (477.075, d16, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
