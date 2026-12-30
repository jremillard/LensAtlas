"""Miniature camera lens, 6 elements, 4.066 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.2051, 0.01077, -0.0032823, -0.0048997, 0.012356, -0.0062523, 0.0023256, -0.0089257),
    2: (18.104, -0.13645, 0.10962, -0.028114, -0.031602, 0.0090065, 0.0045362, -0.0079486),
    3: (21.182, -0.16076, 0.16563, -0.061395, -0.02281, 0.011317, 0.01177, -0.0067407),
    4: (5.596, -0.048387, 0.084079, -0.025856, 0.01233, -0.04017, 0.040388, -0.011693),
    5: (0.0, -0.061164, 0.0010476, 0.0022355, -0.0091614, 0.025589, -0.029317, 0.012999),
    6: (1.8063, -0.072456, -0.012552, 0.0048411, 0.0023523, -0.014071, 0.0093377, -0.001208),
    7: (-37.228, -0.12447, 0.070311, -0.014152, -0.00013223, 0.0025235, -0.0012649, 0.00016684),
    8: (-4.0895, -0.12171, 0.060984, -0.00077555, -0.0020909, -0.00032548, 0.00011049, -1.644e-06),
    9: (-0.94404, -0.059765, -0.00049333, -0.00062566, -0.00096562, 0.0005855, -0.00018807, 2.5175e-05),
    10: (-11490.0, 0.031792, -0.032028, 0.0089943, -0.0015493, 0.00017851, -1.5767e-05, 8.8831e-07),
    11: (-1.711, 0.022112, -0.0157, 0.0058176, -0.00099001, 8.9741e-05, -4.2108e-06, 8.711e-08),
    12: (-198.49, 0.0046393, -0.0084056, 0.0026426, -0.00051203, 5.2735e-05, -2.6549e-06, 5.9377e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.835, 0.654, 1.5439),  # 1
    (6.197, 0.057, None),
    (6.598, 0.207, 1.7174),
    (3.503, 0.321, None),
    (-32.21, 0.427, 1.5439),  # 5
    (-3.83, 0.338, None),
    (-5.774, 0.16, 1.6355),
    (-7.392, 0.357, None),
    (3.063, 0.425, 1.5352),
    (-58.242, 0.799, None),  # 10
    (-1.327, 0.2, 1.5352),
    (-8.352, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.3, None),  # 14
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
