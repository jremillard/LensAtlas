"""Wide-angle lens, 5 elements, 16.087 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.8  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.0796e-05, -7.0655e-08, 4.8647e-11, -3.8393e-16),
    2: (0.0, 4.78e-05, 3.0958e-08, 3.3067e-10, -1.0766e-12),
    8: (0.0, 4.0069e-05, -1.7837e-06, 6.5836e-08, -1.818e-09),
    10: (0.0, 6.3131e-05, 2.7381e-07, -2.1398e-12, 1.7554e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (42.1323, 3.311, 1.67),  # 1
    (14.4682, 13.233, None),
    (178.1089, 3.082, 1.84666),
    (-235.7515, 16.094, None),
    (0.0, 1.0, None),  # 5
    (11.7987, 1.0, 1.80349),
    (6.5321, 7.777, 1.67),
    (-55.1213, 10.503, None),
    (-7.5141, 2.0, 1.5569),
    (-13.2297, 7.024702, None),  # 10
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
