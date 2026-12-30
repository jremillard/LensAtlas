"""Miniature camera lens, 5 elements, 3.385 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.12689, -0.020716, 0.0033191, -0.095519, 0.073232, -0.11237, 0.0),
    2: (-82.506, 0.015087, -0.019787, -0.05289, -0.34053, 0.46899, 0.0),
    4: (98.151, 0.015263, 0.22676, -0.59637, 0.68513, -0.18012, 0.0),
    5: (-7.2366, 0.1298, 0.25181, -0.49181, 0.64065, 0.012023, 0.0),
    6: (-855.18, 0.0062616, -0.09369, 0.19217, -0.17087, -0.14146, 0.0),
    8: (-122.49, -0.059598, 0.022654, -0.23616, 0.11751, 0.10851, -0.18418),
    9: (12.551, -0.00055093, -0.024523, -0.0117, 0.025212, -0.019712, 0.0053291),
    10: (-15.118, -0.24414, 0.072152, 0.014196, -0.0078224, 0.00031412, 0.00012614),
    11: (-6.731, -0.14403, 0.058588, -0.021676, 0.0040813, -0.00028503, 6.4991e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2871, 0.623, 1.53556),  # 1
    (-5.1478, 0.0, None),
    (0.0, 0.04, None),
    (11.0443, 0.3, 1.64),
    (1.6503, 0.2294, None),  # 5
    (9.5136, 0.355, 1.53556),
    (0.0, 0.3257, None),
    (-3.101, 0.4616, 1.64),
    (-5.0681, 0.0635, None),
    (1.5041, 0.5686, 1.53556),  # 10
    (1.1996, 0.1631, None),
    (0.0, 0.3, 1.62),
    (0.0, 0.44, None),  # 13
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
