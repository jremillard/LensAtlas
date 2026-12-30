"""Miniature camera lens, 6 elements, 4.338 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.47982, -0.012214858, 0.007487557, -0.01099464, 0.013388522, -0.009960431, 0.003143529, -0.000298805),
    2: (0.63217, -0.017584584, -0.000885049, 0.007128164, -0.000411934, -0.012232396, 0.00813055, -0.002172135),
    3: (-7.3755, 0.00288309, -0.038227344, 0.003073677, 0.037038629, -0.071154402, 0.033143812, -0.003722386),
    4: (12.527, -0.055148615, -0.032134967, -0.037392016, 0.059503094, -0.067150544, 0.02790265, -0.001396035),
    5: (48448.0, -0.070781336, -0.032378096, -0.059506651, -0.008583994, 0.026792273, 0.003304142, -0.002299568),
    6: (-350940000.0, -0.036729992, 0.042248265, -0.14186402, 0.15057774, -0.087159515, 0.021362679, 0.000381168),
    7: (3.2803, -0.027406175, 0.044221455, 0.072888075, -0.057626593, -0.011796516, 0.020961002, -0.003814838),
    8: (-0.34677, 0.002186624, -0.038630703, 0.060188422, -0.037528373, 0.017765867, -0.002909526, 3.98805e-05),
    9: (-6.6249, 0.018456288, -0.19524506, 0.36225972, -0.4302527, 0.30187986, -0.11181211, 0.016623823),
    10: (-2.809, -0.15409654, 0.23773925, -0.25676007, 0.17114116, -0.063847913, 0.0123, -0.00097),
    11: (-11.63, -0.15409654, 0.031077686, -0.002095249, -0.000271587, 1.18e-05, 7.3e-06, -6.69e-07),
    12: (-4.4125, -0.10988104, 0.016399311, -0.002992301, 0.000320039, -1.74e-05, 4.36e-07, -9.63e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.833, 0.421, 1.7313),  # 1
    (2.379, 0.239, None),
    (2.786, 0.409, 1.514),
    (5.428, 0.303, None),
    (-525.386, 0.259, 1.729),  # 5
    (-512.003, 0.186, None),
    (-2.808, 0.599, 1.53),
    (-1.514, 0.049, None),
    (-1.829, 0.251, 1.614),
    (-4.977, 0.264, None),  # 10
    (1.743, 1.0, 1.5178),
    (1.657, 0.668, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.65, None),  # 14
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
