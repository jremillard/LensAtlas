"""Wide-angle projection lens for a mirror chip, 7.14 mm, F/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.91849, -1.8745e-05, -3.11319e-08, -1.43978e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (51.9847, 2.3, 1.6031),  # 1
    (23.1831, 7.181, None),
    (35.3281, 1.7, 1.6584),
    (19.171, 5.3787, None),
    (23.4029, 2.5, 1.5305),  # 5
    (11.1985, 58.0287, None),
    (55.0592, 1.9967, 1.7174),
    (-400.164, 0.21, None),
    (26.546, 2.1067, 1.62),
    (72.4371, 8.8028, None),  # 10
    (0.0, 6.4253, None),
    (-33.1924, 1.0, 1.8061),
    (16.5257, 4.1274, 1.4875),
    (-21.2661, 8.7953, None),
    (157.223, 1.0, 1.8061),  # 15
    (19.1645, 6.7542, 1.4875),
    (-33.5845, 0.2, None),
    (27.1227, 6.714, 1.4875),
    (-31.0917, 2.0083, None),
    (0.0, 21.41, 1.5168),  # 20
    (0.0, 3.5, None),
    (0.0, 3.0, 1.5085),
    (0.0, 0.5, None),  # 23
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
