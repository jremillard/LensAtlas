"""Eyepiece, 6 elements, 21.22 mm, f/3.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-24.30437, -3.937811e-06, 1.396362e-07, 6.271357e-11, -1.703654e-12),
    6: (-247994.8, -2.10953e-05, 7.343356e-08, 2.774891e-10, -1.528556e-12),
    7: (584.9283, 6.549401e-05, 1.442423e-07, -1.756133e-09, 2.392617e-12),
    8: (-2.859731, 0.000105771, 4.927167e-08, -1.481119e-09, 1.95097e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 10.0, None),  # 1
    (-74.88661, 1.182315, 1.80518),
    (-77.47562, 4.438144, 1.88067),
    (-24.25599, 0.1969599, None),
    (-71.73665, 1.340749, 1.8081),  # 5
    (-911.716, 0.198743, None),
    (494.8345, 1.242744, 1.8155),
    (-61.62204, 0.1995371, None),
    (28.47602, 17.35285, 1.88067),
    (-41.16908, 1.199999, 1.9525),  # 10
    (28.71935, 8.483998, None),  # 11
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
