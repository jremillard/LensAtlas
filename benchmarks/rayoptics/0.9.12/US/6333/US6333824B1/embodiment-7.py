"""Zoom lens, 7 elements, 29 to 78.68 mm, f/4.6 to 12.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12
    1: (8.6357, 9.116651),
    2: (4.0, 26.881694),
    3: (1.1, 57.028818),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (38.885, 0.00032185, 1.0117e-05, -4.2093e-07, 1.9157e-08),
    8: (-97.091, -0.00015964, 1.1607e-05, -2.1807e-07, 2.289e-09),
}  # fmt: skip


def rows(d7, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (263.919, 1.35, 1.79952),  # 1
        (30.5668, 0.15, 1.5254),
        (43.0132, 2.5161, None),
        (72.402, 1.2, 1.72342),
        (12.479, 5.6274, 1.60311),  # 5
        (-9.4997, 0.8, None),
        (0.0, d7, None),
        (-33.35, 0.25, 1.5254),
        (-44.5032, 1.8, 1.61293),
        (-20.6465, 3.8446, None),  # 10
        (-7.9658, 1.3, 1.741),
        (-32.9097, d12, None),  # 12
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
