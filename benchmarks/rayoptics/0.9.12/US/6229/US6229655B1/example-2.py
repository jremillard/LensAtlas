"""Zoom lens, 6 elements, 5.4 to 10.5 mm, f/2.96 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (14.102, 1.0, 5.69422),
    2: (6.837, 2.422, 5.694352),
    3: (1.5, 4.454, 5.69377),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00016907, 3.5415e-06, 8.0238e-08),
    10: (0.0, 0.00079103, 2.4186e-05, 3.0525e-06),
    12: (0.0, -0.0025573, -1.5034e-06, -1.8614e-05),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (14.26, 0.65, 1.53359),  # 1
        (6.334, 2.341, None),
        (24.115, 1.4, 1.5251),
        (5.871, 1.561, None),
        (6.894, 2.091, 1.5834),  # 5
        (13.124, d6, None),
        (0.0, 1.5, None),
        (5.164, 2.262, 1.61555),
        (-9.593, 0.479, None),
        (-5.666, 1.472, 1.5834),  # 10
        (9.833, 0.604, None),
        (22.822, 1.943, 1.5251),
        (-8.802, d13, None),
        (0.0, 3.4, 1.54426),
        (0.0, d15, None),  # 15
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
