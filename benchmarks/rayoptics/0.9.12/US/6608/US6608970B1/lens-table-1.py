"""Zoom lens, 8 elements, 39.3 to 124.06 mm, f/5.6 to 12.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (12.72, 8.263866),
    2: (5.68, 32.37601),
    3: (1.7, 75.3889),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -6.4214e-05, -4.3211e-07, -8.0392e-10, -2.8158e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (19.311, 2.05, 1.6393),  # 1
        (108.4682, 1.3427, None),
        (-16.7203, 1.9949, 1.834),
        (24.0456, 4.6334, 1.48749),
        (-14.8916, 0.6751, None),  # 5
        (42.7697, 1.1, 1.834),
        (18.3712, 3.05, 1.59551),
        (-22.8087, 1.0, None),
        (0.0, d9, None),
        (-112.6192, 2.2, 1.52542),  # 10
        (-1992.616, 0.35, None),
        (-399.7842, 2.0, 1.6398),
        (-43.1727, 5.1239, None),
        (-10.78, 1.5083, 1.7725),
        (-49.8745, d15, None),  # 15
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
