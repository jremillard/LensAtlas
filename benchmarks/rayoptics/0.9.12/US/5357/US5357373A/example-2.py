"""Projection lens for a television tube, 73.4 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 648.748  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.49191e-06, -9.86419e-10, 1.68333e-13, 3.73579e-17),
    2: (0.0, -1.29405e-06, -1.63459e-10, 7.96934e-13, -2.71788e-16),
    3: (0.0, 7.16201e-06, -1.90939e-09, 3.26236e-14, -2.520131e-17),
    4: (0.0, 7.62027e-06, -3.02943e-09, -3.79605e-14, 1.7795e-16),
    7: (0.0, -1.03445e-06, 2.00758e-10, -1.35308e-12, 7.00033e-16),
    8: (0.0, -2.08071e-07, 1.80075e-10, -9.79593e-13, 5.40602e-16),
    9: (0.0, -2.92544e-06, 6.28602e-10, 5.98399e-13, -5.26793e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (68.3943, 7.8, 1.49193),  # 1
    (180.9595, 11.242, None),
    (-57.8182, 3.5, 1.49193),
    (-75.1551, 4.47, None),
    (74.5222, 21.5, 1.5168),  # 5
    (-113.1888, 14.799, None),
    (-222.4125, 7.8, 1.49133),
    (-78.4494, 28.991, None),
    (-42.6087, 3.2, 1.4908),
    (-43.3, 8.0, 1.43828),  # 10
    (0.0, 14.1, 1.55206),  # 11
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
