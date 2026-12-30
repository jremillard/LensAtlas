"""Wide-angle lens, 7 elements, 1.21 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.06  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.00594577, -0.0007019339, 5.341085e-05, -1.960371e-06, 3.028031e-08),
    4: (-1.0, 0.007913306, -0.0004419331, 0.000100063, -2.060385e-05, 3.270284e-06),
    7: (0.0, -0.00400992, 0.0001848761, -4.211e-05, 0.0, 0.0),
    16: (0.0, -0.005856829, 0.0001595434, -2.576744e-05, 8.636259e-07, 0.0),
    17: (0.0, 0.01344493, -0.0006731368, 5.416242e-06, 3.418867e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.797, 0.9, 1.835),  # 1
    (3.919, 1.83, None),
    (20.589, 0.6, 1.74),
    (2.972, 2.63, None),
    (-3.587, 0.4, 1.593),  # 5
    (35.081, 1.04, None),
    (6.149, 1.4, 1.805),
    (-5.47, 0.5, None),
    (0.0, 0.2, None),
    (0.0, 1.75, 1.834),  # 10
    (0.0, 1.75, 1.834),
    (0.0, 0.5, None),
    (4.415, 1.74, 1.722),
    (-3.0, 0.3, 1.881),
    (5.362, 0.67, None),  # 15
    (3.686, 2.2, 1.621),
    (-3.55, 0.61, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.3, None),
    (0.0, 0.5, 1.517),  # 20
    (0.0, 0.53, None),  # 21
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
