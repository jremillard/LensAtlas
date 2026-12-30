"""Wide zoom lens for a projector with one panel, 24-26 mm, F/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15
    1: (25.37, 1.75),
    2: (21.44, 5.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.176309, -4.79786e-07, -4.14749e-09, 2.97471e-12, -1.94906e-15),
}  # fmt: skip


def rows(d4, d15):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (55.686, 4.5, 1.49376),  # 1
        (34.346, 14.75, None),
        (58.276, 3.25, 1.62193),
        (25.916, d4, None),
        (32.728, 2.5, 1.48915),  # 5
        (22.5, 13.99, None),
        (72.931, 10.59, 1.81078),
        (-23.5, 2.5, 1.66297),
        (-300.651, 0.1, None),
        (0.0, 22.65, None),  # 10
        (-51.845, 2.6, 1.81265),
        (122.155, 10.94, 1.62556),
        (-46.977, 0.2, None),
        (-522.658, 7.05, 1.62556),
        (-64.011, d15, None),  # 15
        (141.418, 9.12, 1.62556),
        (-73.854, 4.06, None),
        (-43.805, 3.0, 1.8125),
        (-125.614, 0.2, None),
        (69.129, 10.37, 1.62556),  # 20
        (-251.658, 20.0, None),
        (0.0, 5.6, 1.492),
        (0.0, 6.569683, None),  # 23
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
print(json.dumps(out))
