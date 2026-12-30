"""Digital camera lens with three molded glass lenses, f = 4.81 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.008736287, -0.017037427, 0.01286038, -0.011864836),
    3: (0.0, -0.097374295, 0.030868786, -0.014535324, 0.0021773111),
    4: (0.0, -0.10229721, 0.26279385, -0.14958795, 0.04103175),
    5: (0.0, -0.089026993, 0.15340881, -0.064886346, 0.013833151),
    6: (0.0, -0.10201444, 0.023702697, -0.0044555483, -0.00030694477),
    7: (0.0, -0.058282397, 0.0080708413, -0.0011444392, 4.6453872e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3368858, None),  # 1
    (2.233335, 1.341358, 1.58313),
    (-4.047142, 0.3481508, None),
    (-1.448204, 0.648517, 1.68893),
    (-5.082457, 0.7580749, None),  # 5
    (3.312555, 1.535315, 1.6935),
    (3.976625, 0.5495617, None),
    (0.0, 0.3164125, 1.523),
    (0.0, 0.5787164, None),  # 9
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
