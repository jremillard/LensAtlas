"""Zoom lens, 8 elements, 25.5 to 48.8 mm, f/4.06 to 5.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d17
    1: (24.20021, 3.35776, 46.65558),
    2: (10.94129, 3.35776, 56.04545),
    3: (0.87697, 3.35776, 69.68549),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4557, -7.3809e-10, 3.5998e-14, -4.7697e-12, 1.85e-14),
}  # fmt: skip


def rows(d6, d8, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (66.9735, 2.6507, 1.6968),  # 1
        (15.0529, 5.85, None),
        (41.9348, 2.3412, 1.79668),
        (26.3468, 4.4493, None),
        (24.9776, 4.0233, 1.73037),  # 5
        (50.5858, d6, None),
        (131.4301, 2.1985, 1.49782),
        (-42.6883, d8, None),
        (0.0, 0.1, None),
        (19.3105, 4.0693, 1.54813),  # 10
        (-56.2649, 0.9, None),
        (-27.209, 7.2, 1.75692),
        (25.3419, 1.75, None),
        (-62.4093, 2.7159, 1.59318),
        (-18.0725, 0.7, None),  # 15
        (-49.1938, 2.0333, 1.49782),
        (-26.6507, d17, None),  # 17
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
