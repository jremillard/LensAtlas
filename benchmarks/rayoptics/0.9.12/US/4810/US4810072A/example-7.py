"""Zoom lens, 10 elements, 29 to 48.4 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d18, d21
    1: (30.439, 0.434, 2.15, 36.678771),
    2: (9.615, 6.379, 11.075, 36.693029),
    3: (0.707, 12.324, 20.0, 36.711779),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.78e-07, 5.86e-10, 3.1e-12, -6.28e-16),
}  # fmt: skip


def rows(d6, d17, d18, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (53.94, 1.85, 1.834),  # 1
        (19.04, 7.0, None),
        (-182.25, 1.5, 1.7725),
        (59.52, 2.2, None),
        (35.15, 3.6, 1.80518),  # 5
        (203.79, d6, None),
        (37.52, 3.0, 1.6516),
        (-2850.43, 1.7, None),
        (0.0, 0.7, None),
        (27.27, 3.4, 1.60311),  # 10
        (70.79, 0.27, None),
        (19.47, 4.3, 1.51633),
        (42.72, 1.15, None),
        (2371.94, 2.94, 1.84666),
        (16.28, 1.95, None),  # 15
        (81.24, 2.8, 1.68893),
        (-37.37, d17, None),
        (0.0, d18, None),
        (-62.54, 1.3, 1.744),
        (103.44, 3.5, 1.589),  # 20
        (-46.25, d21, None),  # 21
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
