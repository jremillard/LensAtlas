"""Camera lens, 5 elements, 23.6 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.232101, -0.0001097335, 3.275809e-06, -1.028661e-09, -2.807342e-10),
    2: (0.024925, -4.840651e-05, 2.453583e-06, 2.91414e-08, -6.199666e-10),
    9: (-0.4610933, -0.000164555, -4.033511e-06, -2.632035e-08, -1.186941e-10),
    10: (-0.203088, 2.849651e-06, -7.140121e-06, 4.212446e-08, 1.189653e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-22.435, 1.0, 1.58913),  # 1
    (-30.472, 0.1, None),
    (10.73, 3.3, 1.7725),
    (-83.201, 0.32, None),
    (-45.771, 0.81, 1.78471),  # 5
    (16.247, 2.79, None),
    (29.695, 2.0, 1.80501),
    (-40.261, 7.62, None),
    (-5.015, 1.1, 1.49023),
    (-8.229, 7.126558, None),  # 10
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
