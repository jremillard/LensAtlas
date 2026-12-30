"""Camera lens, 17 elements, 34.31 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.78328e-06, -2.4407e-09, -1.84376e-12, 1.12712e-15, -9.41946e-18),
    28: (0.0, -7.39139e-06, 1.74471e-09, -2.63497e-11, 7.34882e-14, -8.94415e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (80.638, 3.65, 1.58313),  # 1
    (27.99, 10.97, None),
    (-300.298, 2.0, 1.48749),
    (47.192, 3.85, None),
    (191.015, 4.6, 1.91082),  # 5
    (-97.757, 3.9, None),
    (-45.409, 1.84, 1.5927),
    (122.533, 2.85, None),
    (61.121, 8.0, 1.883),
    (-78.649, 0.15, None),  # 10
    (-1091.422, 7.15, 1.43387),
    (-37.396, 0.01, 1.5),
    (-37.462, 1.8, 1.673),
    (-105.779, 7.25, None),
    (41.729, 5.51, 1.91082),  # 15
    (8447.144, 0.6, None),
    (154.585, 4.4, 1.59349),
    (-65.857, 1.56, 1.738),
    (29.779, 5.83, None),
    (0.0, 7.13, None),  # 20
    (-22.3, 4.25, 1.497),
    (-17.289, 0.02, 1.5),
    (-17.302, 1.5, 1.69895),
    (-52.827, 0.19, None),
    (93.554, 7.4, 1.59522),  # 25
    (-33.188, 0.0, 2.19192),
    (-33.188, 0.15, None),
    (-100.115, 4.43, 1.854),
    (-41.598, 39.006259, None),  # 29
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
