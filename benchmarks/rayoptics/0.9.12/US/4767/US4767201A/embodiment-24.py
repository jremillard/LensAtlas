"""Camera lens, 5 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    6: (0.0466658, 0.000994571, 0.0, 3.90452e-06, 2.85712e-08, -1.57715e-10, 2.47038e-12, 8.06277e-14, 1.45368e-15, 2.14475e-17),
    9: (0.00137436, -4.31652e-06, 0.0, 8.26933e-10, 1.23673e-11, 2.13704e-13, 3.51398e-15, 5.25111e-17, 0.0, 9.19426e-21),
    10: (0.0969262, 0.00257038, 0.0, 5.02112e-07, 2.69935e-08, -4.21703e-10, -7.62587e-12, -1.41752e-12, 0.0, -6.48079e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.161, 8.33, 1.62041),  # 1
    (55.286, 3.23, None),
    (-72.62, 1.67, 1.84666),
    (48.792, 0.81, None),
    (56.205, 2.67, 1.492),  # 5
    (102.794, 0.33, None),
    (60.098, 6.17, 1.69895),
    (-50.252, 21.84, None),
    (-16.068, 2.67, 1.492),
    (-22.965, 46.3, None),  # 10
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
                coefs=[0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
