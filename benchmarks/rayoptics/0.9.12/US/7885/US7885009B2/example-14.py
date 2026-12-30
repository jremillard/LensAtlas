"""Projection lens, 6 elements, 7.9 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.0, -0.0054337, 0.0056526, -0.00097086, -0.00047799, 0.00010731, 5.2504e-05, -1.0431e-05, -3.5676e-06, 3.0675e-07, 2.0881e-07, 1.0748e-08, -1.4097e-08, 1.3345e-09, 0.0, 0.0, -3.707e-27, -4.6588e-29, -4.6588e-31),
    2: (-1.0, -0.0014025, -0.0047886, 0.01564, -0.011623, 0.0031116, 0.00026686, -0.00020116, -3.4798e-05, 1.5997e-05, 2.7001e-06, -1.3161e-06, 1.105e-07, 0.0, 0.0, -6.0386e-25, -4.6588e-27, -4.6588e-29, -4.6588e-31),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.618, 0.75, 1.8035),  # 1
    (3.941, 3.03, None),
    (-172.649, 2.081, 1.8467),
    (-11.937, 2.234, None),
    (0.0, 3.669, None),  # 5
    (-11.097, 1.742, 1.8),
    (-7.338, 3.003, None),
    (-149.682, 0.75, 1.8467),
    (8.873, 3.674, 1.497),
    (-12.026, 4.889, None),  # 10
    (17.335, 3.808, 1.713),
    (-46.158, 0.994, None),
    (0.0, 13.6, 1.5163),
    (0.0, 0.01445612, None),  # 14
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
