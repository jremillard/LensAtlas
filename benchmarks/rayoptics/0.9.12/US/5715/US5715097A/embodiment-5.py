"""Zoom lens, 9 elements, 25.5 to 49 mm, f/3.99 to 5.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d17, d19
    1: (23.00371, 3.08299, 8.94177, 33.32364),
    2: (11.77277, 3.08299, 0.76762, 52.72873),
    3: (0.96377, 3.08299, 12.15414, 52.15121),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4557, -7.3809e-10, 3.5998e-14, -4.7697e-12, 1.85e-14),
}  # fmt: skip


def rows(d6, d8, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (73.5448, 2.6507, 1.67024),  # 1
        (15.059, 5.85, None),
        (32.6766, 2.3412, 1.79668),
        (22.8175, 4.4493, None),
        (23.5734, 4.0233, 1.73037),  # 5
        (41.2846, d6, None),
        (139.6614, 2.1985, 1.49782),
        (-39.4137, d8, None),
        (0.0, 0.1, None),
        (19.7135, 5.0, 1.54813),  # 10
        (-49.1562, 0.9, None),
        (-25.9106, 7.2, 1.75692),
        (25.5963, 1.75, None),
        (-76.4528, 2.7159, 1.59318),
        (-17.1669, 0.7, None),  # 15
        (-73.1646, 2.0333, 1.59318),
        (-35.6707, d17, None),
        (-48.1373, 2.0, 1.64),
        (-65.2859, d19, None),  # 19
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
