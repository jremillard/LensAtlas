"""Projection television lens with liquid cooling, 90.31 mm F/1.02, lens 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-14.205306, 1.92669e-06, -1.85054e-09, 5.75077e-13, -6.05405e-17),
    2: (1.5, 7.18758e-08, -4.05008e-10, 2.13188e-13, -1.6127e-17),
    3: (8.0, 2.07465e-06, 4.74347e-11, 6.19323e-14, -1.81834e-17),
    4: (8.3999996, 1.76511e-06, -2.71126e-10, 1.43099e-13, -2.74519e-17),
    8: (0.0, -3.7656e-07, 1.2034e-10, -3.00848e-14, 6.05881e-18),
    9: (-15.3, -2.64597e-07, 1.96982e-09, -1.17973e-12, 1.13858e-16),
    10: (0.0, 1.16291e-06, 1.80247e-09, -7.02182e-13, 1.9307e-17),
    11: (0.0, -1.59847e-06, 1.35363e-09, -6.40009e-13, 1.66139e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (85.301, 8.874, 1.49334),  # 1
    (248.1, 20.146, None),
    (-596.5, 9.2, 1.49334),
    (-590.0, 4.9334, None),
    (81.066, 22.7, 1.59137),  # 5
    (-235.0, 1.08, None),
    (-270.0, 4.0, 1.5889),
    (-450.0, 10.8, None),
    (18535.0, 8.4, 1.49334),
    (-241.19, 30.0, None),  # 10
    (-56.0, 3.405, 1.49334),
    (-58.0, 11.49, 1.44704),
    (0.0, 14.1, 1.56232),
    (-350.0, 0.0, None),  # 14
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
