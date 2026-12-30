"""Miniature camera lens, 6 elements, 3.03 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-3.0092, 0.059026, 4.8892, -113.37, 1651.2, -16044.0, 107950.0, -514460.0, 1754300.0, -4275600.0),
    2: (7.581, -0.024261, -0.79398, 21.354, -381.28, 4394.2, -34358.0, 187440.0, -724060.0, 1985200.0),
    3: (-0.8102, -0.12952, 0.24488, -3.1238, 16.238, -53.182, 89.818, -14.871, -220.95, 338.62),
    4: (0.0, 0.13513, -3.6309, 0.35087, 388.94, -5042.2, 35141.0, -156920.0, 473260.0, -977010.0),
    5: (0.0, 0.3214, -3.1924, -22.039, 634.98, -6616.8, 41806.0, -177840.0, 529970.0, -1121700.0),
    6: (-41.4921, 0.55426, -6.3935, 48.159, -264.31, 1014.6, -2744.1, 5253.2, -7078.3, 6567.4),
    7: (-99.0, 0.24606, -6.2019, 40.0, -164.26, 455.29, -866.46, 1127.9, -981.32, 543.16),
    8: (0.0, 0.045901, -2.8998, 11.744, -20.001, -21.893, 210.92, -581.97, 963.72, -1070.0),
    9: (0.0, 0.15527, -0.97459, 0.83106, 3.944, -14.247, 23.253, -22.583, 13.656, -4.9568),
    10: (-1.0, 0.21688, -0.20341, -0.60923, 2.1455, -2.0921, -2.3584, 9.9505, -14.711, 12.986),
    11: (-54.459, -0.18592, 0.026451, 0.19484, -0.20783, -0.0086299, 0.1916, -0.19803, 0.1117, -0.040672),
    12: (-4.3871, -0.22637, 0.29683, -0.33354, 0.30339, -0.21415, 0.11374, -0.044883, 0.013088, -0.0028003),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3252, 0.3649, 1.55),  # 1
    (2.6664, 0.2901, None),
    (-40.2198, 0.3461, 1.55),
    (-4.1656, 0.0409, None),
    (-10.2195, 0.215, 1.68),  # 5
    (-18.6532, 0.1248, None),
    (-183.896, 0.215, 1.67),
    (5.4727, 0.2108, None),
    (-2.4635, 0.6863, 1.55),
    (-0.791, 0.1878, None),  # 10
    (2.5066, 0.42, 1.54),
    (0.7092, 0.6786, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3197, None),  # 14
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
