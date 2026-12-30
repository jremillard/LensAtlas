"""Camera lens, 2 elements, 7.408 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.1929, -0.00039407, -0.00014333, 5.0607e-06, -3.0841e-07),
    2: (-5.107, -0.0017361, -0.00057085, 2.3311e-05, 2.2019e-07),
    4: (-0.31098, -0.0061367, -0.00014512, 0.00012263, -3.7188e-05),
    5: (6.6661, 0.0023442, 0.0004882, -0.00031412, 1.674e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.754, 3.6523, 1.491),  # 1
    (3.786, 1.1972, None),
    (0.0, 1.0, None),
    (3.396, 2.157, 1.491),
    (-10.265, 5.035201, None),  # 5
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
