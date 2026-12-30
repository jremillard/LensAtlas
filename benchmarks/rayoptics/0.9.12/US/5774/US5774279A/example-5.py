"""Camera lens, 5 elements, 4.4 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.52344, 0.00037933, 0.00019937, -5.8843e-06, -5.2792e-07, 8.1861e-08),
    7: (-2.3438, 0.00065833, 5.7156e-05, -2.2859e-05, 4.651e-06, -2.8499e-07),
    9: (-8.0635, -0.0001944, 0.00010483, -2.1995e-05, 1.8697e-06, -4.2737e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.74, 1.17, 1.492),  # 1
    (3.39, 9.04, None),
    (0.0, 1.0, 1.492),
    (0.0, 3.6, None),
    (9.468, 1.5, 1.48749),  # 5
    (-8.173, 0.5, None),
    (7.128, 3.2, 1.492),
    (-3.5, 1.2, 1.583),
    (-41.355, 0.5, None),
    (-10.29, 1.2, 1.583),  # 10
    (-74.509, 1.0, None),
    (0.0, 2.8, 1.51633),
    (0.0, 1.793075, None),  # 13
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
