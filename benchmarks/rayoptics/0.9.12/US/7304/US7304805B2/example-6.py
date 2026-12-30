"""Zoom lens, 14 elements, 77.53 to 290.11 mm, f/4.4 to 6.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d14, d19, d24
    1: (3.0, 29.41, 0.76, 22.67, 38.971856),
    2: (31.95, 17.34, 12.83, 17.27, 44.38551),
    3: (58.0, 1.4, 28.77, 1.65, 60.019424),
}

ASPHERES = {  # surface: K, A4, A6
    6: (0.0, -3.2343e-07, -8.56937e-10),
}  # fmt: skip


def rows(d5, d10, d14, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (92.255, 0.8, 1.805181),  # 1
        (60.449, 6.54, 1.51633),
        (823.809, 0.2, None),
        (90.202, 4.5, 1.51633),
        (836.515, d5, None),  # 5
        (-155.829, 1.6, 1.63555),
        (-65.459, 3.0, 1.834807),
        (30.405, 6.39, None),
        (43.038, 3.26, 1.846659),
        (196.468, d10, None),  # 10
        (0.0, 10.19, None),
        (-917.821, 2.2, 1.805181),
        (69.031, 4.53, 1.517417),
        (-34.259, d14, None),
        (102.408, 4.11, 1.48749),  # 15
        (-29.639, 2.5, 1.834),
        (-118.233, 9.42, None),
        (58.509, 3.56, 1.571351),
        (-82.582, d19, None),
        (58080.73, 1.34, 1.772499),  # 20
        (34.674, 2.41, None),
        (-99.654, 1.4, 1.712995),
        (35.999, 2.2, 1.728249),
        (-1453.857, d24, None),  # 24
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
