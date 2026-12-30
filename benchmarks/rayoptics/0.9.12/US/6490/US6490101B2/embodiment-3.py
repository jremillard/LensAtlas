"""Lens with several focus positions, 10 elements, 36 to 36.91 mm, f/3.6 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d19
    1: (1e10, 13.534, 57.79828),
    2: (1435.908, 12.588, 58.74405),
    3: (178.1176, 5.792, 65.54002),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, 1.186e-05, 4.108e-09, 9.616e-12),
    19: (0.0, 1.32e-05, 1.544e-08, 9.317e-11),
}  # fmt: skip


def rows(d11, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (49.118, 2.0, 1.7725),  # 1
        (24.26, 7.882, None),
        (40.987, 2.0, 1.72916),
        (18.147, 12.696, None),
        (40.861, 5.059, 1.72151),  # 5
        (145.859, 2.047, None),
        (-668.374, 8.442, 1.54072),
        (-25.603, 7.888, 1.83481),
        (-378.567, 0.605, None),
        (-161.531, 6.75, 1.51742),  # 10
        (-29.941, d11, None),
        (27.219, 5.466, 1.48749),
        (-80.64, 1.3, 1.84666),
        (-260.582, 4.365, None),
        (0.0, 9.486, None),  # 15
        (76.988, 1.3, 1.84666),
        (40.749, 0.881, None),
        (193.449, 2.203, 1.58636),
        (-148.734, d19, None),  # 19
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
