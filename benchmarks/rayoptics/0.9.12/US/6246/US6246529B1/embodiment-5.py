"""Zoom lens, 11 elements, 20.6 to 34.01 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d10, d20
    1: (14.851, 8.485, 36.909249),
    2: (1.2, 1.4, 53.149395),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, -9.67e-06, -1.87e-08, -8.47e-11),
    20: (0.0, 2.53e-06, -6.23e-09, -2.97e-10),
}  # fmt: skip


def rows(d7, d10, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (54.9, 1.5, 1.7725),  # 1
        (17.929, 7.3, None),
        (71.7, 1.5, 1.804),
        (24.6, 0.28, 1.53256),
        (19.581, 8.93, None),  # 5
        (37.35, 3.05, 1.84666),
        (84.318, d7, None),
        (56.405, 5.0, 1.51742),
        (-23.707, 1.5, 1.804),
        (-59.155, d10, None),  # 10
        (0.0, 1.7, None),
        (0.0, 2.73, 1.61772),
        (-33.209, 0.1, None),
        (24.406, 5.4, 1.48749),
        (-24.406, 1.5, 1.8061),  # 15
        (135.0, 8.38, None),
        (46.238, 2.08, 1.84666),
        (21.5, 1.73, None),
        (-139.0, 3.0, 1.58913),
        (-22.003, d20, None),  # 20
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
print(json.dumps(out))
