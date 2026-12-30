"""Zoom projection lens, 16 elements, 15.87 to 30.6 mm, f/2.29 to 3.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.79  # no value depends on it

POSITIONS = {  # d2, d11, d15, d29, d31
    1: (1.33, 7.13, 23.05, 34.01, 0.4746959),
    2: (6.65, 4.87, 11.0, 42.97, 0.479819),
    3: (4.35, 3.52, 0.8, 56.82, 0.4871182),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-8.94776, 3.82802e-05, -9.05276e-08, 1.04961e-09, -5.94446e-12, 1.94986e-14),
}  # fmt: skip


def rows(d2, d11, d15, d29, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (118.022, 2.2, 1.5168),  # 1
        (0.0, d2, None),
        (83.614, 2.0, 1.80139),
        (15.804, 5.46, None),
        (-27.998, 1.0, 2.0816),  # 5
        (23.484, 6.48, 1.71736),
        (-16.251, 0.8, None),
        (-14.365, 1.4, 1.8042),
        (-42.434, 0.21, None),
        (155.641, 3.05, 1.7495),  # 10
        (-37.776, d11, None),
        (-16.628, 1.4, 1.497),
        (-25.613, 0.21, None),
        (0.0, 2.14, 1.54814),
        (-64.394, d15, None),  # 15
        (0.0, 3.74, 1.5924),
        (-35.189, 0.2, None),
        (34.041, 6.18, 1.497),
        (-26.245, 1.52, 1.7859),
        (-103.019, 3.53, None),  # 20
        (-35.875, 1.4, 1.8042),
        (-77.151, 7.78, None),
        (-86.757, 2.63, 1.68893),
        (-30.234, 4.02, None),
        (89.629, 2.5, 2.0816),  # 25
        (20.319, 5.04, 1.497),
        (-79.817, 0.25, None),
        (63.771, 2.35, 1.72342),
        (0.0, d29, None),
        (0.0, 3.0, 1.48745),  # 30
        (0.0, d31, None),  # 31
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
