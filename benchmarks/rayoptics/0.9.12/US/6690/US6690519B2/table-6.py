"""Zoom lens, 17 elements, 29 to 290 mm, f/3.5 to 6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d25, d28, d32
    1: (1.65, 23.81, 3.88, 8.74, 40.83492),
    2: (27.73, 11.81, 4.86, 3.33, 79.14055),
    3: (62.41, 2.0, 5.08, 1.72, 94.12977),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-1.0, 6.0871e-06, -7.4293e-09, 2.1207e-11),
    30: (-1.0, 3.6092e-05, 8.0903e-09, 2.4403e-10),
}  # fmt: skip


def rows(d6, d17, d25, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (123.929, 1.9, 1.80518),  # 1
        (74.565, 1.58, None),
        (76.288, 7.83, 1.497),
        (-1540.221, 0.2, None),
        (69.789, 6.64, 1.5924),  # 5
        (331.278, d6, None),
        (971.756, 0.45, 1.527),
        (971.756, 1.0, 1.83481),
        (20.067, 5.7, None),
        (-78.398, 0.9, 1.804),  # 10
        (66.921, 0.1, None),
        (31.935, 5.05, 1.84666),
        (-61.396, 2.81, None),
        (-27.179, 0.9, 1.83481),
        (42.221, 0.0, None),  # 15
        (42.221, 2.46, 1.80518),
        (255.886, d17, None),
        (0.0, 0.5, None),
        (22.677, 5.25, 1.497),
        (-77.66, 0.13, None),  # 20
        (48.465, 2.92, 1.48749),
        (-502.332, 0.1, None),
        (29.958, 5.13, 1.51633),
        (-27.943, 0.9, 1.80518),
        (154.378, d25, None),  # 25
        (-32.254, 3.0, 1.80518),
        (-15.039, 0.9, 1.804),
        (-178.526, d28, None),
        (42.962, 3.6, 1.58913),
        (-57.412, 1.03, None),  # 30
        (-130.394, 0.9, 1.83481),
        (90.699, d32, None),  # 32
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
