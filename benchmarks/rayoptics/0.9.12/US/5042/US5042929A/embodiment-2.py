"""Projection lens for a liquid crystal light valve, 54.3 mm, F/2.4, second version. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (3.26392, -9.32108e-07, 2.14344e-10, -2.66231e-13, -8.12476e-17),
    14: (11.3124, -1.74325e-06, -1.24408e-09, -1.89063e-13, 1.87837e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (90.598, 8.44, 1.69389),  # 1
    (437.144, 0.5, None),
    (81.682, 3.55, 1.51815),
    (23.44, 34.0, None),
    (46.816, 14.1, 1.69644),  # 5
    (-50.34, 3.56, None),
    (-38.127, 3.37, 1.69389),
    (52.944, 5.67, None),
    (-93.148, 6.5, 1.62542),
    (-33.956, 0.5, None),  # 10
    (218.041, 10.31, 1.68066),
    (-86.691, 49.5, None),
    (478.206, 9.84, 1.49373),
    (165.096, 3.5, None),
    (0.0, 1.8, 1.5),  # 15
    (0.0, 0.0, None),  # 16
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
