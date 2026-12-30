"""Projection television lens with liquid cooling, 90.13 mm F/1, lens 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-14.205306, -4.99132e-07, -7.52281e-10, 3.04572e-13, -3.17985e-17),
    2: (1.5, -9.63142e-07, 4.48452e-10, -1.48606e-13, 3.24547e-17),
    3: (8.0, 2.70666e-06, 3.5049e-10, -2.62215e-13, 4.22459e-17),
    4: (8.34, 2.08869e-06, -1.90134e-10, 2.77475e-14, -1.42593e-17),
    7: (0.0, -7.29331e-07, -1.99626e-10, 6.48129e-15, -1.12055e-18),
    8: (0.0, -1.29715e-06, 1.84357e-10, -1.46193e-13, 2.60704e-17),
    9: (-15.3, -1.7071e-07, 2.13023e-09, -1.37605e-12, 1.09708e-16),
    10: (0.0, 1.58758e-06, 2.05252e-09, -9.15005e-13, 5e-17),
    11: (0.0, -1.89756e-06, 1.72825e-09, -1.08034e-12, 3.39635e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (112.98, 8.874, 1.49334),  # 1
    (415.4, 17.286, None),
    (-562.36, 9.2, 1.49334),
    (-339.15, 8.1494, None),
    (76.594, 22.7, 1.59137),  # 5
    (-235.0, 3.08, None),
    (-270.0, 4.0, 1.5884),
    (-450.0, 9.3, None),
    (18535.0, 8.4, 1.49334),
    (-400.0, 29.5, None),  # 10
    (-55.499, 3.405, 1.49334),
    (-58.0, 11.49, 1.44704),
    (0.0, 14.1, 1.56232),
    (-350.0, 0.0, None),  # 14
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
