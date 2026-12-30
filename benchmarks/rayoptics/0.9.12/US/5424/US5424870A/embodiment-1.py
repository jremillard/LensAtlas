"""Zoom lens, 8 elements, 36.2 to 80 mm, f/3.4 to 6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (2.6, 11.939, 8.353573),
    2: (7.289, 5.466, 22.52752),
    3: (9.694, 1.111, 41.88574),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.2885, 5.2838e-05, -1.6127e-07, -9.4636e-11, 0.0, 0.0),
    2: (-6.0746, 0.00010023, -1.7348e-07, 9.7667e-10, 0.0, 0.0),
    4: (0.0166, -1.05e-05, -1.058e-07, -3.2915e-10, 0.0, 0.0),
    5: (2.8251, -9.171e-05, 1.1568e-07, 3.8759e-09, 0.0, 0.0),
    8: (5.1569, 8.5074e-05, 3.7075e-07, 2.8854e-08, 0.0, 0.0),
    10: (-1.71455, 1.0021e-06, -6.9726e-08, -7.6029e-10, 0.0, 0.0),
    14: (0.0, 1.8002e-05, -1.9331e-07, 7.1173e-09, -7.5435e-11, 2.7973e-13),
    16: (-0.43494, -2.4716e-06, -3.593e-08, 3.0477e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (63.093, 1.5, 1.76182),  # 1
        (29.959, 1.0, None),
        (16.66, 3.2, 1.5168),
        (-416.604, d4, None),
        (-61.801, 1.093, 1.801),  # 5
        (18.313, 1.539, None),
        (47.466, 3.492, 1.71736),
        (-19.665, 3.795, None),
        (54.207, 1.695, 1.7985),
        (17.721, 1.492, None),  # 10
        (36.824, 3.974, 1.51728),
        (-13.659, 0.0, None),
        (0.0, d13, None),
        (-22.255, 2.699, 1.70055),
        (-17.086, 3.418, None),  # 15
        (-12.252, 1.799, 1.67),
        (-188.626, d17, None),  # 17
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
