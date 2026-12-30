"""Zoom lens, 15 elements, 29 to 68 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d21, d27
    1: (48.1, 2.53, 15.74, 38.735412),
    2: (13.45, 14.0, 8.7, 45.772998),
    3: (1.5, 23.63, 3.09, 51.38745),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.8313e-06, -5.6731e-09, 4.8649e-12, -1.168e-14),
    13: (0.0, -3.0059e-06, -2.5869e-09, 1.3157e-12, -5.6482e-15),
}  # fmt: skip


def rows(d7, d15, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (205.777, 2.0, 1.7859),  # 1
        (32.445, 0.13, 1.5201),
        (28.555, 10.44, None),
        (-303.554, 2.0, 1.7725),
        (82.015, 0.2, None),  # 5
        (58.493, 6.01, 1.84666),
        (898.697, d7, None),
        (42.73, 4.75, 1.5924),
        (180.989, 2.08, None),
        (858.995, 1.7, 1.84666),  # 10
        (51.095, 6.4, 1.48749),
        (-100.47, 0.1, None),
        (45.297, 0.1, 1.5201),
        (45.297, 6.86, 1.6968),
        (-964.373, d15, None),  # 15
        (0.0, 1.39, None),
        (1303.927, 3.56, 1.80518),
        (-56.499, 1.5, 1.55963),
        (56.499, 3.68, None),
        (-43.761, 1.8, 1.55963),  # 20
        (2067.812, d21, None),
        (-267.321, 4.8, 1.5924),
        (-29.739, 0.1, None),
        (60.415, 4.6, 1.5924),
        (-89.154, 2.09, None),  # 25
        (-32.189, 1.6, 1.80518),
        (-156.925, d27, None),  # 27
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
