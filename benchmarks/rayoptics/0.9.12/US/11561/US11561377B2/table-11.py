"""Miniature camera lens, 5 elements, 3.82 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.00064472, 0.039617, -0.30616, 1.6233, -5.3208, 10.577, -12.518, 8.0721, -2.2044),
    2: (0.0, -0.14273, -0.0032185, 0.94742, -4.3121, 11.868, -20.576, 20.838, -10.806, 2.013),
    3: (0.0, -0.14991, 0.266, 0.30324, -0.19007, -7.1951, 29.967, -55.504, 51.048, -18.866),
    4: (0.0, -0.024634, 0.49752, -2.4942, 17.725, -78.787, 211.01, -333.79, 288.18, -104.21),
    5: (0.0, -0.23018, -0.24415, 2.3412, -14.397, 52.948, -122.53, 172.5, -135.21, 45.46),
    6: (0.0, -0.1961, 0.033477, -0.49087, 2.0853, -5.454, 8.6579, -8.1547, 4.1862, -0.88598),
    7: (0.0, 0.0059581, -0.10941, 0.18499, -0.24227, 0.20513, -0.11643, 0.043503, -0.0093119, 0.00083919),
    8: (-2.0796, 0.071309, -0.094691, 0.084113, 0.016856, -0.063125, 0.038879, -0.011404, 0.0016817, -0.00010041),
    9: (0.0, -0.10681, -0.030995, 0.14276, -0.10232, 0.038518, -0.008769, 0.0012202, -9.6144e-05, 3.307e-06),
    10: (-1.0, -0.22463, 0.13678, -0.065852, 0.024107, -0.0065365, 0.0012386, -0.0001542, 1.1415e-05, -3.8157e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3233, 0.6154, 1.55),  # 1
    (5.0762, 0.0648, None),
    (43.922, 0.22, 1.67),
    (4.8941, 0.3651, None),
    (-92.6, 0.3608, 1.55),  # 5
    (94.2, 0.4109, None),
    (-28.9382, 0.5871, 1.55),
    (-1.6445, 0.5271, None),
    (-2.4228, 0.3062, 1.54),
    (2.5489, 0.3092, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.3835, None),  # 12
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
