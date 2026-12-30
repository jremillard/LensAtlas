"""Zoom lens, 14 elements, 17.5 to 53.4 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.88  # no value depends on it

POSITIONS = {  # d5, d12, d18, d25
    1: (42.8436, 1.35, 19.7385, 38.60008),
    2: (14.8965, 13.3293, 14.043, 42.86334),
    3: (1.75, 27.3038, 5.5486, 52.63636),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 4.5945e-06, 6.6733e-10, 7.6647e-12, -9.799e-15, 5.9536e-18),
    6: (0.0, -1.8403e-06, -3.8975e-12, 2.856e-12, 0.0, 0.0),
    11: (0.0, 1.397e-06, -3.5452e-11, -6.7107e-13, -4.1794e-16, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (61.1778, 2.5, 1.796681),  # 1
        (23.8595, 22.2571, None),
        (-53.4452, 1.3, 1.49782),
        (74.5711, 2.8345, 1.80518),
        (251.165, d5, None),  # 5
        (144.7881, 3.2432, 1.6691),
        (-101.9877, 0.1, None),
        (115.7173, 1.0, 1.84666),
        (33.8371, 5.6799, 1.618),
        (-316.7089, 4.914, None),  # 10
        (54.0448, 4.9363, 1.744429),
        (-201.4533, d12, None),
        (0.0, 1.2, None),
        (195.2821, 3.6562, 1.84666),
        (-28.8371, 1.0, 1.804),  # 15
        (92.5612, 1.9195, None),
        (-39.0662, 1.0, 1.804),
        (115.0637, d18, None),
        (-89.5048, 3.2808, 1.49782),
        (-27.7764, 0.1, None),  # 20
        (335.0242, 2.6731, 1.618),
        (-64.1525, 0.1077, None),
        (49.9637, 6.1661, 1.49782),
        (-32.4974, 1.0, 1.84666),
        (-283.4287, d25, None),  # 25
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
