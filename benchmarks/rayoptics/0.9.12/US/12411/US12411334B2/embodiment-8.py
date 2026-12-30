"""Headset eyepiece, 3 elements, 18.19 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.91  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-5.3525, -6.9119e-06, -4.9302e-08, -8.7928e-11, -6.0233e-13, -1.6016e-15, 1.8562e-17, -8.8664e-20),
    3: (-7.5221, -7.6849e-06, -2.7343e-08, -1.0237e-10, -2.354e-13, -2.0726e-17, 1.6676e-18, -4.9534e-21),
    4: (-17.631, -7.9976e-08, 1.1354e-08, 9.2473e-12, -1.2075e-14, -5.7442e-17, -1.3546e-19, 3.1761e-22),
    9: (-30.407, -1.4962e-06, -8.2575e-10, -7.7597e-14, 4.5237e-15, -1.8839e-18, -4.6076e-20, 3.2783e-22),
    10: (-1.105, 3.5987e-07, 1.0984e-09, 2.3102e-12, 1.7381e-15, 2.8049e-18, 1.3546e-20, 2.7089e-23),
    11: (-30.407, -1.4962e-06, -8.2575e-10, -7.7597e-14, 4.5237e-15, -1.8839e-18, -4.6076e-20, 3.2783e-22),
    17: (-30.407, -1.4962e-06, -8.2575e-10, -7.7597e-14, 4.5237e-15, -1.8839e-18, -4.6076e-20, 3.2783e-22),
    18: (-1.105, 3.5987e-07, 1.0984e-09, 2.3102e-12, 1.7381e-15, 2.8049e-18, 1.3546e-20, 2.7089e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 15.0, None),  # 1
    (34.173, 6.274, 1.544),
    (42.937, 4.857, None),
    (110.714, 2.135, 1.544),
    (0.0, 0.1, 1.533),  # 5
    (0.0, 0.1, 1.533),
    (0.0, 0.1, 1.533),
    (0.0, 1.89, None),
    (129.3, 7.063, 1.544),
    (-68.753, -7.063, "mirror"),  # 10
    (129.3, -1.89, None),
    (0.0, -0.1, 1.533),
    (0.0, -0.1, 1.533),
    (0.0, 0.1, "mirror"),
    (0.0, 0.1, 1.533),  # 15
    (0.0, 1.89, None),
    (129.3, 7.063, 1.544),
    (-68.753, 2.28, None),
    (0.0, 0.1, 1.533),
    (0.0, 0.1, 1.533),  # 20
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
