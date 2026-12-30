"""Zoom lens, 13 elements, 35.996 to 102 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d23
    1: (3.8115, 19.5387, 21.0986, 38.118158),
    2: (15.897, 11.6067, 18.2634, 47.786112),
    3: (26.6032, 4.0902, 16.2417, 56.349997),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.056e-06, 1.251e-08, -8.668e-11, 2.457e-13),
    22: (0.0, -4.476e-06, 1.07e-08, -4.857e-11, 1.316e-13),
}  # fmt: skip


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (146.457, 2.5, 1.86074),  # 1
        (73.024, 11.5, 1.5168),
        (-189.533, 0.1, None),
        (44.101, 8.5, 1.62041),
        (106.011, d5, None),  # 5
        (103.749, 1.5, 1.77279),
        (18.09, 6.5, None),
        (-26.398, 1.5, 1.79668),
        (125.417, 0.2, None),
        (48.765, 9.0, 1.69911),  # 10
        (-15.829, 1.5, 1.84042),
        (-69.654, d12, None),
        (83.09, 4.5, 1.5168),
        (-73.258, 0.2, None),
        (38.601, 11.0, 1.51823),  # 15
        (-29.849, 2.0, 1.86074),
        (-138.715, d17, None),
        (60.854, 6.0, 1.79631),
        (-91.396, 0.1, None),
        (72.68, 5.0, 1.51823),  # 20
        (-61.765, 3.5, None),
        (-35.691, 2.0, 1.90265),
        (105.287, d23, None),  # 23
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
