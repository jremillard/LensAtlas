"""Camera lens, 6 elements, 100 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.5733e-06, 2.401e-09, -8.7607e-12, 1.3224e-14, -7.3693e-18),
    11: (0.0, 9.7451e-07, -5.7074e-10, 1.3471e-11, -2.2856e-14, 2.217e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (40.038, 11.0, 1.60311),  # 1
    (89.697, 3.9, None),
    (200.406, 4.5, 1.4914),
    (419.759, 4.05, None),
    (-115.402, 4.5, 1.84666),  # 5
    (173.053, 6.13, None),
    (98.045, 13.16, 1.7885),
    (-107.103, 12.59, None),
    (389.923, 6.04, 1.67003),
    (-149.987, 10.07, None),  # 10
    (-29.066, 4.53, 1.4914),
    (-222.175, 33.80279, None),  # 12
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
