"""Zoom lens, 9 elements, 5.4 to 16 mm, f/2.5 to 4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.27  # no value depends on it

POSITIONS = {  # d8, d16, d18, d20
    1: (19.792, 2.469, 3.687, -0.001864357),
    2: (6.504, 7.577, 3.687, -0.002240935),
    3: (2.186, 12.497, 3.687, -0.004294554),
}

ASPHERES = {  # surface: K, A4, A6
    15: (0.0, -0.000657, -4.6e-05),
    17: (0.0, 3.23e-05, 1.22e-06),
}  # fmt: skip


def rows(d8, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (43.222, 2.76, 1.58913),  # 1
        (-131.211, 0.2, None),
        (39.383, 1.0, 1.83481),
        (10.511, 2.23, None),
        (739.767, 1.0, 1.804),  # 5
        (8.734, 1.7, None),
        (11.244, 2.16, 1.80518),
        (43.222, d8, None),
        (0.0, 0.7, None),
        (13.083, 1.92, 1.6968),  # 10
        (-334.168, 0.5, None),
        (6.122, 1.72, 1.65844),
        (63.558, 2.38, 1.80518),
        (4.871, 0.55, None),
        (15.842, 2.26, 1.58913),  # 15
        (-97.797, d16, None),
        (30.292, 1.8, 1.6935),
        (-63.729, d18, None),
        (0.0, 1.8, 1.51633),
        (0.0, d20, None),  # 20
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
