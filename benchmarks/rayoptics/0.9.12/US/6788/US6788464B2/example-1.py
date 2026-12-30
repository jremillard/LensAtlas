"""Zoom lens, 16 elements, 29 to 101.44 mm, f/4.16 to 5.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d17, d23, d29
    1: (2.28, 13.91, 0.8, 9.13, 38.124621),
    2: (12.25, 7.96, 4.16, 5.77, 47.613595),
    3: (28.44, 1.34, 6.49, 3.43, 51.546598),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    25: (0.0, 1.45326e-06, -1.66852e-08, 2.67704e-10, -1.39088e-12),
}  # fmt: skip


def rows(d5, d13, d17, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (108.591, 1.5, 1.84666),  # 1
        (54.43, 7.79, 1.622992),
        (1851.906, 0.2, None),
        (41.822, 6.07, 1.712995),
        (115.785, d5, None),  # 5
        (92.731, 1.2, 1.834),
        (12.487, 4.75, None),
        (-35.612, 1.1, 1.804),
        (33.983, 0.2, None),
        (24.005, 4.55, 1.84666),  # 10
        (-41.539, 0.5, None),
        (-24.641, 1.0, 1.772499),
        (-67.354, d13, None),
        (0.0, 0.39, None),
        (27.872, 1.0, 1.84666),  # 15
        (14.768, 5.3, 1.603112),
        (-35.206, d17, None),
        (22.069, 3.27, 1.517417),
        (-24.545, 1.0, 1.834807),
        (4016.395, 1.8, None),  # 20
        (-62.727, 2.82, 1.84666),
        (-14.382, 1.0, 1.72342),
        (44.669, d23, None),
        (-6743.672, 3.83, 1.583126),
        (-26.332, 0.15, None),  # 25
        (60.361, 5.25, 1.517417),
        (-25.811, 1.72, None),
        (-19.913, 1.4, 1.805181),
        (-134.908, d29, None),  # 29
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
