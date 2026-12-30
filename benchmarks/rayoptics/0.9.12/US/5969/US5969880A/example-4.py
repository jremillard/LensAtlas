"""Zoom lens, 9 elements, 39.01 to 135 mm, f/4.7 to 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (2.5, 14.21, 9.86),
    2: (9.59, 7.51, 29.71),
    3: (17.45, 2.3, 66.94),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 5.2537e-05, -1.8561e-08, 0.0),
    14: (0.0, 8.0546e-05, -1.5656e-07, 5.9799e-09),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-34.104, 1.5, 1.84666),  # 1
        (-48.983, 0.1, None),
        (33.6, 3.35, 1.48749),
        (-68.0, d4, None),
        (-19.92, 1.5, 1.883),  # 5
        (19.92, 2.91, 1.76182),
        (-287.519, 0.64, None),
        (33.0, 2.0, 1.51823),
        (392.42, 1.59, None),
        (23.537, 1.5, 1.84666),  # 10
        (16.0, 3.57, 1.58636),
        (-19.904, 1.3, None),
        (0.0, d13, None),
        (-123.609, 2.6, 1.58547),
        (-32.594, 3.6, None),  # 15
        (-10.663, 1.5, 1.72916),
        (-174.303, d17, None),  # 17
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
