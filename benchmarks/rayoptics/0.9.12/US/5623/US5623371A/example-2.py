"""Camera lens, 9 elements, 50 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d8, d14
    1: (1e10, 1.6251, 2.0, 2.3976),
    2: (524.45, 1.467, 1.292, 7.7494),
    3: (74.761, 0.4, 2.0, 55.0738),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 9.647e-06, 4.9878e-08, -5.3776e-10, 3.2522e-12),
}  # fmt: skip


def rows(d4, d8, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (68.7064, 1.7, 1.8061),  # 1
        (26.2445, 2.327, None),
        (25.8586, 5.5, 1.81554),
        (-142.165, d4, None),
        (29.346, 1.92, 1.83481),  # 5
        (35.8017, 1.592, None),
        (-66.5874, 2.968, 1.58144),
        (30.5368, d8, None),
        (0.0, 5.276, None),
        (-16.9524, 1.15, 1.69895),  # 10
        (64.7026, 3.273, 1.7725),
        (-33.5334, 0.14, None),
        (-546.6155, 3.677, 1.83481),
        (-24.8379, d14, None),
        (-622.9217, 4.8, 1.51009),  # 15
        (-25.9229, 0.929, None),
        (-25.4089, 1.15, 1.6228),
        (-113.0229, 38.503577, None),  # 18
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
