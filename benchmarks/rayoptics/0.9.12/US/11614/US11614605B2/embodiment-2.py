"""Infrared lens with four plastic lenses, 4 elements, 3.61 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.92875, -0.0063721, 0.0076307, 0.0013404, -0.002069, 8.5302e-05, 8.8449e-05, 4.7436e-05),
    2: (-0.31648, -0.035334, -0.011912, 0.010021, -0.002783, -0.00058866, -9.2964e-05, 0.00024694),
    4: (-1.2265, -0.024142, -0.012338, -0.0052146, -0.0041831, 0.0016874, 0.00042839, 0.00028263),
    5: (2.8518, -0.0089309, -0.015229, -0.019173, 0.0070247, -0.0014204, 0.00053459, 0.00019863),
    6: (-41.253, -0.026597, 0.041108, -0.071291, 0.050861, -0.020662, 0.0036663, -0.00045144),
    7: (-1.1086, 0.089199, -0.060473, 0.027145, -0.0071344, 0.0016846, -0.00049462, 0.00010708),
    8: (-11.109, -0.051612, -0.0061204, 0.006346, 0.00049868, -0.00074596, 0.00014271, -8.7651e-06),
    9: (-6.1104, -0.026298, -0.013365, 0.009397, -0.0027589, 0.00041756, -3.0267e-05, 7.0273e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.794, 0.515, 1.6199),  # 1
    (2.187, 0.343, None),
    (0.0, 0.039, None),
    (2.19, 0.512, 1.6199),
    (3.542, 0.973, None),  # 5
    (-2.538, 0.35, 1.6199),
    (-1.608, 0.038, None),
    (1.785, 0.536, 1.6199),
    (1.273, 0.965, None),
    (0.0, 0.3, 1.51),  # 10
    (0.0, 0.2, None),  # 11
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
