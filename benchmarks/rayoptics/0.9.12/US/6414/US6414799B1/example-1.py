"""Zoom lens, 17 elements, 9.2 to 35.5 mm, f/2.007 to 2.328. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d12, d13, d19, d26, d32
    1: (1.0, 31.555, 9.475, 6.748, 1.7, 1.29),
    2: (15.911, 16.623, 4.871, 8.658, 4.403, 1.29),
    3: (27.466, 5.088, 1.5, 9.436, 6.997, 1.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -8.0364e-06, 8.1241e-08, -1.9286e-09, 1.7517e-11),
    26: (0.0, 1.4849e-05, 1.6305e-08, -8.0908e-11, 1.6693e-13),
}  # fmt: skip


def rows(d5, d12, d13, d19, d26, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (84.3229, 2.5, 1.84666),  # 1
        (46.9479, 7.2222, 1.618),
        (213.1431, 0.15, None),
        (43.5892, 5.7376, 1.7725),
        (120.8546, d5, None),  # 5
        (65.425, 1.8, 1.7725),
        (12.7426, 7.2504, None),
        (518.2953, 1.5, 1.84666),
        (73.8369, 2.2847, None),
        (-50.7599, 1.4, 1.48749),  # 10
        (18.2832, 4.0189, 1.80518),
        (106.5482, d12, None),
        (0.0, d13, None),
        (34.7436, 2.9677, 1.84666),
        (-53.559, 0.1, None),  # 15
        (30.9459, 3.0469, 1.6935),
        (-46.126, 0.218, None),
        (-38.1348, 1.0, 1.80518),
        (20.7424, d19, None),
        (-13.5, 1.294, 1.80518),  # 20
        (-246.7759, 3.8309, 1.618),
        (-20.3394, 0.1303, None),
        (61.8595, 4.9657, 1.618),
        (-26.9518, 0.6609, None),
        (248.9494, 2.7894, 1.6935),  # 25
        (-39.8402, d26, None),
        (0.0, 24.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 1.57, 1.54771),
        (0.0, 1.0, None),  # 30
        (0.0, 0.8, 1.523),
        (0.0, d32, None),  # 32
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
