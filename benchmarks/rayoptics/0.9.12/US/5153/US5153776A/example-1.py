"""Zoom lens, 11 elements, 28.85 to 102.83 mm, f/2.88 to 8.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d23
    1: (31.27, 12.18, 6.51),
    2: (16.02, 4.8, 32.59),
    3: (2.0, 1.0, 74.07),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -1.0908e-05, -2.3676e-08, -2.3232e-10),
}  # fmt: skip


def rows(d6, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (33.333, 1.8, 1.7725),  # 1
        (19.124, 10.42, None),
        (180.54, 1.4, 1.72916),
        (95.8, 0.43, None),
        (25.676, 2.75, 1.80518),  # 5
        (33.182, d6, None),
        (0.0, 0.5, None),
        (31.551, 2.82, 1.56883),
        (53.64, 0.08, None),
        (22.557, 2.93, 1.51633),  # 10
        (-231.235, 3.87, None),
        (-56.714, 1.21, 1.80518),
        (26.984, 1.0, None),
        (104.466, 3.18, 1.59551),
        (-27.27, 0.2, None),  # 15
        (48.981, 2.27, 1.54739),
        (-41.957, d17, None),
        (-38.056, 3.02, 1.69895),
        (-21.111, 3.72, None),
        (-18.485, 1.5, 1.7725),  # 20
        (56.024, 3.17, None),
        (-115.228, 1.7, 1.69895),
        (-67.121, d23, None),  # 23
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
