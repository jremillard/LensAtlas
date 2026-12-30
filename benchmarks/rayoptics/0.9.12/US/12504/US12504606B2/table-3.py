"""Telephoto lens, 5 elements, 30.9 mm, f/4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.32294, 0.0001994264, 9.286518e-06, 6.398143e-07, -2.944503e-08, 3.597162e-09, -1.152636e-10),
    2: (0.0, 0.0005995384, 6.859981e-06, -8.969488e-07, 2.089469e-08, -7.893727e-10, 0.0),
    4: (0.0, -0.0001716042, -2.291262e-06, -6.444615e-07, 3.968568e-07, 0.0, 0.0),
    5: (-0.05493, -0.0004182969, 1.154593e-05, -1.078649e-05, 9.431159e-07, -1.446364e-08, 0.0),
    7: (-4.64603, -0.0007435703, -2.272012e-05, 1.108718e-05, -5.754344e-07, -6.978795e-08, 5.652417e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.388, 2.3, 1.5348),  # 1
    (-12.916, 0.05, None),
    (-16.737, 1.33, 1.61444),
    (8.254, 1.567, None),
    (8.605, 1.522, 1.65037),  # 5
    (-8.592, 0.05, None),
    (-12.452, 0.767, 1.63492),
    (8.497, 0.23, None),
    (51.891, 0.8, 1.5441),
    (10.245, 17.0, None),  # 10
    (0.0, 0.11, 1.5168),
    (0.0, 0.59, None),  # 12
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
