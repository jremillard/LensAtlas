"""Telephoto lens, 13 elements, 102.643 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 2.199e-07, -4.073e-11, -2.713e-13, 4.702e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (232.7446, 5.46, 1.59349),  # 1
    (-941.7204, 0.1, None),
    (99.9598, 9.402, 1.49782),
    (-635.5941, 0.1, None),
    (67.8117, 13.106, 1.49782),  # 5
    (-170.8316, 3.5, 1.64769),
    (136.6574, 8.654, None),
    (-132.4272, 4.4, 1.80809),
    (-82.8793, 2.5, 1.48749),
    (43.9005, 16.649, None),  # 10
    (76.6763, 6.7, 1.74397),
    (-145.7505, 0.1, None),
    (365.2993, 1.8, 1.51742),
    (35.1561, 7.5, None),
    (0.0, 5.022, None),  # 15
    (-52.4116, 1.8, 1.60482),
    (48.3217, 8.5, 1.76457),
    (-99.2231, 0.1, None),
    (302.9147, 7.0, 1.72916),
    (-46.5754, 1.8, 1.61532),  # 20
    (63.2075, 2.0, None),
    (63.5028, 6.0, 1.90265),
    (-264.5316, 44.624536, None),  # 23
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
