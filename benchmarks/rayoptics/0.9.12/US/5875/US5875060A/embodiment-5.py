"""Zoom lens, 5 elements, 95 to 150 mm, f/8.8 to 13.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11
    1: (9.117, 105.588086),
    2: (4.927, 126.482956),
    3: (1.5, 153.468182),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    10: (0.0, -2.1201e-05, -1.4938e-07, 1.6926e-09, -9.3664e-12, 2.2122e-14, -1.5424e-17, 0.0),
    11: (-1.0, -1.0965e-05, -1.2427e-07, 1.3872e-09, -6.3245e-12, 7.9407e-15, 1.0563e-17, -6.8916e-21),
}  # fmt: skip


def rows(d5, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-79.016, 1.034, 1.58913),  # 1
        (19.576, 3.505, None),
        (23.7, 3.963, 1.5251),
        (72.286, 3.5, None),
        (0.0, d5, None),  # 5
        (59.036, 6.089, 1.48749),
        (-42.994, 0.152, None),
        (40.804, 8.089, 1.5168),
        (-620.243, 5.364, None),
        (53.789, 2.905, 1.5834),  # 10
        (21.906, d11, None),  # 11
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
