"""Projection television lens with liquid cooling, 89.47 mm F/1, lens 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-14.205306, 1.81161e-06, -1.8188e-09, 4.93904e-13, -4.44977e-17),
    2: (1.5, 4.78526e-07, -5.76838e-10, 3.61505e-13, -5.85045e-17),
    3: (8.0, 1.05968e-06, 2.18392e-10, 3.29367e-15, -9.38718e-18),
    4: (8.3999996, 6.04039e-07, -1.05414e-10, 2.82509e-14, 1.17689e-17),
    8: (0.0, -5.23821e-07, 3.8615e-11, 3.41462e-16, 1.15405e-18),
    9: (-15.3, -2.81921e-07, 1.7744e-09, -1.02161e-12, 1.07908e-16),
    10: (0.0, 1.16291e-06, 1.80247e-09, -7.02182e-13, 1.9307e-17),
    11: (0.0, -8.30584e-07, -3.19962e-10, 7.06789e-13, -2.63143e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (87.06, 8.874, 1.49334),  # 1
    (166.59, 13.907, None),
    (-737.56, 9.2, 1.49334),
    (-188.83, 10.482, None),
    (90.712, 22.7, 1.59137),  # 5
    (-235.0, 1.08, None),
    (-270.0, 4.0, 1.5889),
    (-450.0, 10.8, None),
    (18535.0, 8.4, 1.49334),
    (-241.19, 30.0, None),  # 10
    (-52.268, 3.405, 1.49334),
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
