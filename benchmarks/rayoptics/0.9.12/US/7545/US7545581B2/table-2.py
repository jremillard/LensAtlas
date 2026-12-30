"""Zoom projection lens, 13 elements, 15.93 to 30.81 mm, f/2.29 to 3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d9, d21, d25
    1: (25.57, 34.07, 0.4922002),
    2: (8.6, 47.36, 0.4797895),
    3: (1.07, 58.78, 0.4589577),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-19.025, 5.2119e-05, -1.05056e-07, 6.14188e-10, -1.87554e-12, 4.05243e-15),
    16: (-22.6029, 2.51165e-05, 4.88938e-09, -1.99229e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (50.887, 2.0, 1.8061),  # 1
        (13.798, 5.43, None),
        (-331.371, 1.84, 1.713),
        (26.839, 4.84, 1.7552),
        (-108.172, 4.78, None),  # 5
        (-14.114, 7.08, 1.8042),
        (-33.941, 0.2, None),
        (988.991, 2.57, 1.8045),
        (-64.114, d9, None),
        (28.159, 6.07, 1.497),  # 10
        (-110.424, 0.23, None),
        (38.88, 4.18, 1.497),
        (206.915, 6.58, None),
        (-33.87, 1.07, 1.788),
        (21.455, 4.68, 1.58313),  # 15
        (-229.966, 0.21, None),
        (34.855, 6.31, 1.5168),
        (-29.433, 0.29, None),
        (-436.35, 1.2, 1.8042),
        (20.695, 7.93, 1.48749),  # 20
        (-31.056, d21, None),
        (-100.0, 3.0, 1.8042),
        (-44.0, 0.63, None),
        (0.0, 3.0, 1.48745),
        (0.0, d25, None),  # 25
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
