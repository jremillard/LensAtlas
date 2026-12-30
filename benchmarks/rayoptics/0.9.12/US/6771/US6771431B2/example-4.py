"""Zoom lens, 7 elements, 1 to 3.02 mm, f/2.76 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (3.05, 0.74, 0.73, 0.203201),
    2: (0.8, 2.3, 0.59, 0.216802),
    3: (0.21, 3.44, 0.49, 0.222783),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.93649, 0.163156, -0.0626538, 0.0290381, -0.00744152),
    5: (-0.116109, -0.0482655, -0.0215781, -0.0813904, 0.0142574),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (19.057, 0.29, 1.80238),  # 1
        (0.967, 0.34, None),
        (1.809, 0.38, 1.84666),
        (6.158, d4, None),
        (0.883, 0.4, 1.74013),  # 5
        (2.228, 0.11, 1.647689),
        (0.757, 0.29, None),
        (0.0, 0.09, None),
        (1.966, 0.09, 1.84666),
        (1.101, 0.33, 1.603112),  # 10
        (-3.172, d11, None),
        (2.504, 0.27, 1.48749),
        (-14.081, d13, None),
        (0.0, 0.37, 1.51633),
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
