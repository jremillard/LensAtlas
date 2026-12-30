"""Zoom lens, 12 elements, 5.9 to 56 mm, f/2.8 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d15, d20, d22
    1: (0.81, 21.95, 15.05, 0.8, 2.94),
    2: (12.75, 10.02, 10.94, 4.91, 2.94),
    3: (20.86, 1.9, 13.2, 2.65, 2.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, -3.5695e-05, 2.2601e-06, -9.7278e-08, 1.3092e-09),
    13: (-1.0, 1.3713e-05, 2.4311e-07, 0.0, 0.0),
    16: (-1.0, -6.2768e-05, 1.6857e-07, -6.9577e-09, 0.0),
}  # fmt: skip


def rows(d5, d12, d15, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (49.28, 1.4, 1.84666),  # 1
        (28.156, 5.6, 1.497),
        (-144.83, 0.1, None),
        (24.886, 3.7, 1.72916),
        (74.471, d5, None),  # 5
        (31.213, 1.0, 1.8502),
        (6.813, 2.87, None),
        (-14.908, 2.37, 1.80518),
        (-6.29, 0.9, 1.883),
        (17.13, 0.1, None),  # 10
        (13.902, 2.19, 1.76182),
        (-41.864, d12, None),
        (14.423, 2.5, 1.497),
        (-9.484, 1.0, 1.60342),
        (-40.103, d15, None),  # 15
        (14.758, 2.21, 1.58913),
        (-39.788, 6.5, None),
        (19.151, 1.0, 1.84666),
        (6.53, 3.0, 1.51742),
        (31.321, d20, None),  # 20
        (0.0, 2.0, 1.51633),
        (0.0, d22, None),  # 22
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
