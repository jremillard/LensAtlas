"""Zoom lens, 9 elements, 25.5 to 49 mm, f/4.11 to 5.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d17, d19
    1: (25.1878, 3.20606, 0.7517, 43.15633),
    2: (11.34141, 3.20606, 8.80504, 43.15633),
    3: (0.72238, 3.20606, 20.67313, 43.15633),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.417, -7.3809e-10, 3.5998e-14, -4.7697e-12, 1.85e-14),
}  # fmt: skip


def rows(d6, d8, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (64.0409, 2.6891, 1.6968),  # 1
        (15.6891, 5.9348, None),
        (41.4498, 2.3751, 1.79631),
        (23.3644, 4.5138, None),
        (23.7576, 4.0816, 1.73037),  # 5
        (48.8286, d6, None),
        (130.1185, 1.8, 1.49782),
        (-41.9974, d8, None),
        (0.0, 0.1, None),
        (19.6744, 5.0, 1.54813),  # 10
        (-55.3931, 0.9429, None),
        (-26.9934, 7.5429, 1.75692),
        (25.3973, 1.8333, None),
        (-83.9032, 2.8452, 1.59318),
        (-17.8349, 0.7333, None),  # 15
        (-202.1955, 2.1302, 1.49782),
        (-45.8117, d17, None),
        (-60.1374, 2.0, 1.5168),
        (-85.7705, d19, None),  # 19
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
