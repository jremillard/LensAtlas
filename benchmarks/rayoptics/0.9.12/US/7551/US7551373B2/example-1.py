"""Camera lens, 4 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.034218217, -0.0031262495, -0.0003668106, 9.3735651e-05),
    4: (0.0, 6.4929823e-05, 0.040967634, -0.022454456, 0.0040608674),
    8: (0.0, -0.090511761, 0.059798747, -0.025137363, 0.0041193885),
    9: (0.0, 0.077338867, -0.085749292, 0.076864636, -0.012366457),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (33.63381, 0.62999, 1.77249),  # 1
    (2.82026, 1.86897, None),
    (-10.74864, 0.55999, 1.53048),
    (1.94062, 0.94499, None),
    (3.54825, 1.17598, 1.80518),  # 5
    (-5.71192, 0.90299, None),
    (0.0, 0.89599, None),
    (13.75076, 1.07098, 1.53048),
    (-1.38598, 0.80416, None),
    (0.0, 0.85399, 1.546),  # 10
    (0.0, 0.21, 1.5255),
    (0.0, 0.604154, None),  # 12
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
