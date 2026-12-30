"""Zoom lens, 7 elements, 29 to 112 mm, f/5.2 to 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d13
    1: (4.38, 10.46, 8.333436),
    2: (4.38, 4.59, 28.550642),
    3: (0.55, 2.05, 74.605672),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 8.282e-06, 6.651e-08, 0.0),
    8: (0.0, 5.77e-05, -1.493e-07, 1.853e-09),
    10: (0.0, 4.728e-05, -1.333e-07, 5.892e-09),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-18.886, 1.2, 1.77),  # 1
        (-123.486, 1.75, 1.70719),
        (-60.439, d3, None),
        (16.324, 5.18, 1.48749),
        (-10.533, 1.5, 1.84493),  # 5
        (-69.448, 0.32, None),
        (48.921, 2.83, 1.73077),
        (-18.149, 0.75, None),
        (0.0, d9, None),
        (-47.122, 2.69, 1.58547),  # 10
        (-21.031, 4.69, None),
        (-10.077, 1.4, 1.78912),
        (-104.909, d13, None),  # 13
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
