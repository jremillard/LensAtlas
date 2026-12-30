"""Camera lens, 7 elements, 26 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.16027, -1.0812e-05, -8.747e-07, 2.319e-08, -2.831e-10, 0.0),
    12: (1.86379, 8.402e-05, -1.3126e-07, 1.0935e-08, -1.2076e-10, 7.082e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-16.362, 1.0, 1.8467),  # 1
    (-67.915, 0.1, None),
    (30.544, 2.5, 1.883),
    (-20.7579, 0.1, None),
    (0.0, 4.74, None),  # 5
    (-10.198, 0.8, 1.5955),
    (54.454, 3.11, 1.883),
    (-14.721, 3.62, None),
    (-14.435, 0.8, 1.80809),
    (-25.787, 2.43, None),  # 10
    (128.626, 3.44, 1.85135),
    (-18.8376, 2.78, None),
    (-17.1852, 1.2, 1.72151),
    (-495.639, 10.12, None),
    (0.0, 1.3, 1.5168),  # 15
    (0.0, 0.544132, None),  # 16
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
