"""Zoom lens, 5 elements, 9.16 to 16.9 mm, f/3.3 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (12.753, 9.856, 0.00126255),
    2: (7.081, 12.212, 0.0027299),
    3: (2.934, 15.393, 0.003801418),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.44206, 0.000107743, -6.88401e-07, 6.22159e-08, -8.90237e-10),
    6: (-1.181905, 0.000340501, -1.0488e-05, 1.33698e-06, -7.99645e-08),
    7: (-0.284026, 0.00029433, -5.32832e-06, -8.69632e-07, 5.11946e-08),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (48.9654, 1.0, 1.80348),  # 1
        (6.4201, 2.219, None),
        (8.6559, 2.002, 1.80519),
        (14.6554, d4, None),
        (0.0, 0.45, None),  # 5
        (5.4696, 2.36, 1.69078),
        (-29.7518, 0.52, None),
        (10.012, 0.52, 1.84667),
        (4.2552, 3.669, None),
        (19.8824, 1.27, 1.48749),  # 10
        (-71.0785, d11, None),
        (0.0, 1.39, 1.5168),
        (0.0, d13, None),  # 13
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
