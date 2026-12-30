"""Wide-angle lens, 14 elements, 20 mm, f/4.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.49052, -1.98717e-05, -5.91439e-09, -3.86113e-11, 1.98139e-14),
    28: (0.0, 1.45989e-05, 2.1162e-08, 3.28508e-11, 3.79819e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (56.064, 3.2, 1.80518),  # 1
    (29.0913, 5.7, None),
    (49.066, 3.5, 1.58313),
    (16.9033, 8.38, None),
    (68.06, 5.83, 1.60342),  # 5
    (-85.1111, 0.2, None),
    (-143.0751, 1.8, 1.497),
    (14.6351, 4.82, None),
    (103.3094, 4.24, 1.69895),
    (-59.1749, 1.29, None),  # 10
    (-24.1421, 1.2, 1.60311),
    (-265.1757, 0.2, None),
    (34.6845, 9.83, 1.62588),
    (-33.5764, 4.43, None),
    (0.0, 2.19, None),  # 15
    (-38.7928, 1.0, 1.83481),
    (52.2167, 0.2, None),
    (18.2633, 2.82, 1.5927),
    (-70.9081, 0.2, None),
    (34.9432, 1.0, 1.834),  # 20
    (11.3993, 5.95, 1.497),
    (-19.1964, 1.97, None),
    (-13.1581, 1.2, 1.834),
    (-164.6546, 0.15, None),
    (105.7267, 8.63, 1.497),  # 25
    (-16.9574, 0.15, None),
    (-61.8572, 5.0, 1.58313),
    (-26.8314, 52.71, None),  # 28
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
