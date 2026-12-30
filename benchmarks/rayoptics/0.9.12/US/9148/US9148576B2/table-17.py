"""Zoom lens, 17 elements, 10.3 to 100.21 mm, f/3.6579 to 5.876. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.51  # no value depends on it

POSITIONS = {  # d6, d15, d22, d26, d30
    1: (0.93, 19.9939, 1.3754, 6.4996, 9.8031),
    2: (21.0041, 5.7856, 2.509, 5.366, 20.7424),
    3: (33.8012, 1.5907, 0.5, 7.375, 28.8244),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 8.18698e-06, -2.73054e-07, 1.74363e-09, -8.23298e-12),
    17: (0.0, -0.000101823, 2.8422e-06, -6.99155e-08, -7.96183e-10),
    18: (0.0, 0.00046059, 3.1883e-06, -1.41926e-07, 0.0),
    26: (0.0, -1.47382e-05, -1.68264e-06, 1.30906e-07, -2.85225e-09),
}  # fmt: skip


def rows(d6, d15, d22, d26, d30):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (65.0172, 1.3, 1.91048),  # 1
        (36.21, 0.01, 1.57046),
        (36.21, 6.0, 1.49845),
        (-2179.515, 0.2, None),
        (35.2814, 4.0027, 1.62032),  # 5
        (183.6531, d6, None),
        (42.2125, 0.2, 1.517),
        (42.6979, 0.8, 1.91695),
        (8.4806, 4.0102, None),
        (-40.2053, 0.65, 1.91695),  # 10
        (19.8739, 0.4, None),
        (15.7705, 2.9108, 1.93323),
        (-39.4484, 0.7583, None),
        (-17.4656, 0.6, 1.77621),
        (-52.0671, d15, None),  # 15
        (0.0, 1.2, None),
        (8.5883, 3.075, 1.58547),
        (-25.0697, 0.44, None),
        (171.5901, 0.5, 1.91048),
        (10.4093, 1.6207, None),  # 20
        (25.6522, 3.1313, 1.59489),
        (-9.9776, d22, None),
        (46.2354, 1.2, 1.81263),
        (-53.264, 0.01, 1.57046),
        (-53.264, 0.6, 1.80558),  # 25
        (13.2084, d26, None),
        (-11.9913, 0.63, 1.81263),
        (-21.7212, 0.2, None),
        (57.2469, 2.149, 1.48914),
        (-29.7248, d30, None),  # 30
        (0.0, 2.8, 1.51872),
        (0.0, 1.0, None),  # 32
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
