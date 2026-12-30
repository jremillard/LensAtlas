"""Zoom lens, 10 elements, 46 to 78 mm, f/4 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d20
    1: (13.08, 18.623413),
    2: (8.49, 30.336445),
    3: (1.58, 60.244518),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, 1.586e-05, 2.594e-08, 2.678e-10),
}  # fmt: skip


def rows(d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (88.699, 2.0, 1.60232),  # 1
        (18.75, 6.41, None),
        (183.0, 2.6, 1.49),
        (-356.636, 1.63, None),
        (46.709, 2.9, 1.62856),  # 5
        (96.903, 4.93, None),
        (19.522, 3.0, 1.6761),
        (26.1, 8.71, None),
        (0.0, 1.52, None),
        (33.429, 4.26, 1.51633),  # 10
        (-31.236, 1.4, 1.80518),
        (714.43, 1.0, None),
        (-315.457, 2.2, 1.73077),
        (-31.281, d14, None),
        (-102.437, 3.8, 1.62516),  # 15
        (-24.253, 1.0, None),
        (-37.406, 1.6, 1.77913),
        (-116.511, 4.72, None),
        (-18.335, 2.0, 1.7725),
        (-75.376, d20, None),  # 20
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
