"""Endoscope objective, 7 elements, 0.566 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.029  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.017775, 0.0514143, -0.146876, 0.0966753),
    6: (-10.486544, 0.181585, -0.0961834, 0.0249683, -0.00257298),
    18: (0.0, 0.17781, -0.137418, 0.137236, -0.0190231),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.286885, 1.883),  # 1
    (0.79205, 0.467213, None),
    (0.0, 0.468048, 1.9343),
    (-2.84888, 0.081967, None),
    (-21.31148, 0.870556, 1.5163),  # 5
    (1.12433, 0.567778, None),
    (0.0, 0.491803, 1.5163),
    (0.0, 0.02459, None),
    (0.0, 0.087009, None),
    (12.29508, 0.948401, 1.816),  # 10
    (-4.49367, 0.170697, None),
    (2.32825, 1.270492, 1.7292),
    (-2.73661, 0.327869, 1.9343),
    (-28.22847, 0.233287, None),
    (0.0, 0.327869, 1.5163),  # 15
    (0.0, 0.118685, None),
    (2.87047, 1.147541, 1.5163),
    (-2.86885, 0.532787, None),
    (0.0, 0.737705, 1.5163),
    (0.0, 0.57377, 1.5163),  # 20
    (0.0, 0.0, None),  # 21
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
