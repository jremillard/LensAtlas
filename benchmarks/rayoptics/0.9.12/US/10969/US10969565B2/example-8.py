"""Dot projector lens, 4 lenses, 4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.5592, 0.20451, -0.76718, 0.13377, 3.0263, -7.9566, 0.0, 0.0),
    2: (0.0, 0.39981, -1.2211, 4.9526, -17.683, 3.8928, 50.109, -42.296),
    3: (0.0, 0.13489, -7.5732, 52.784, -887.73, 9883.1, -61758.0, 162680.0),
    4: (-23.2762, 3.0761, -21.121, 238.13, -2946.6, 26793.0, -137810.0, 297920.0),
    5: (-59.9999, -0.61013, 4.1908, -17.786, 53.101, -84.057, 33.219, 42.226),
    6: (3.9766, -0.40151, 0.24365, 18.245, -114.16, 338.74, -493.19, 284.08),
    7: (3.7315, -0.34922, -0.11731, 10.731, -59.213, 152.96, -192.17, 92.682),
    8: (-0.2036, -0.05822, -0.02941, -0.08088, 1.159, -4.7132, 7.4302, -4.3784),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.9545, 0.611, 1.6337),  # 1
    (-14.0366, 0.4969, None),
    (-1.1836, 0.28, 1.74),
    (1.1399, 0.5675, None),
    (-2.1723, 0.3606, 1.526),  # 5
    (-1.7141, 0.068, None),
    (-2.0344, 0.446, 1.81),
    (-1.0563, -0.3911, None),
    (0.0, 0.0, None),  # 9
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
