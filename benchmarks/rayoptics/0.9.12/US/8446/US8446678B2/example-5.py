"""Zoom lens, 14 elements, 6.05251 to 29.95844 mm, f/3.9438 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.3  # no value depends on it

POSITIONS = {  # d9, d14, d17, d22, d24
    1: (0.59715, 8.86423, 7.17325, 3.54306, 5.38194),
    2: (5.39994, 4.06909, 4.71443, 4.86863, 6.51275),
    3: (8.16582, 1.29558, 0.69992, 13.89888, 1.49945),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.3194, 5.2239e-05, -3.8234e-06, 6.466e-08),
    6: (0.1028, -9.5972e-05, 1.0792e-05, -2.9962e-07),
    7: (-0.0611, 1.4691e-07, -8.1251e-07, -1.2322e-08),
    12: (-0.3278, 0.00097162, -0.00012498, 5.4205e-06),
    13: (-1.0249, 0.0004011, -1.7438e-06, 0.0),
    14: (2.51, 0.00070971, -8.9379e-05, 4.293e-06),
    18: (-0.5992, 3.9914e-05, 2.4558e-05, -1.1059e-06),
    19: (-0.7493, 0.00021838, 2.7442e-05, -1.3651e-06),
    23: (-0.6951, -1.8452e-05, 1.1428e-05, -3.9082e-07),
}  # fmt: skip


def rows(d9, d14, d17, d22, d24):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (26.5979, 1.0, 2.14352),  # 1
        (10.3157, 2.0, None),
        (0.0, 9.8, 2.14352),
        (0.0, 0.2, None),
        (40.8381, 0.1, 1.63494),  # 5
        (23.7933, 2.4, 1.8061),
        (-30.1715, 0.15, None),
        (19.113, 1.8, 1.8061),
        (-119.8394, d9, None),
        (-34.9794, 0.5, 1.816),  # 10
        (10.9296, 0.9, None),
        (-14.693, 0.6, 1.6935),
        (8.7042, 0.5, 1.73),
        (37.7922, d14, None),
        (0.0, 0.7, None),  # 15
        (22.5727, 1.0, 1.58913),
        (-41.7124, d17, None),
        (9.5707, 2.5, 1.83481),
        (-37.83, 0.15, None),
        (16.6509, 1.6, 1.6968),  # 20
        (-18.929, 0.5, 2.00069),
        (8.3709, d22, None),
        (12.6634, 1.6, 1.5254),
        (-58.3642, d24, None),
        (-7.6262, 0.6, 2.14352),  # 25
        (-15.2919, 2.0, 1.51633),
        (-7.0092, 0.6, None),
        (0.0, 0.8, 1.51633),
        (0.0, 0.8, None),  # 29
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
print(json.dumps(out))
