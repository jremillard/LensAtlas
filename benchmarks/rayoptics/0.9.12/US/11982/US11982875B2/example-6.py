"""Wide-angle lens, 7 elements, 2.24 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-40.874, 0.085109, -0.03497, 0.013901, -0.0040495, 0.00076823, -8.6239e-05, 4.4095e-06, 0.0, 0.0),
    2: (-0.2279, 0.25348, -0.11063, 0.10634, -0.034829, -3.2786e-05, 0.00048937, 0.0, 0.0, 0.0),
    3: (-99.0, 0.01848, -0.060079, -0.0025423, 0.019214, -0.0080465, 0.0, 0.0, 0.0, 0.0),
    4: (90.0, 0.073141, -0.12972, 0.12677, -0.1002, 0.050854, 0.0, 0.0, 0.0, 0.0),
    6: (1.6471, 0.088668, -0.12121, 0.31737, -1.0451, 1.7018, -1.1096, 0.0, 0.0, 0.0),
    7: (-2.6706, 0.030536, -0.14807, 0.17308, -0.18741, 0.12981, -0.071491, 0.0, 0.0, 0.0),
    9: (-14.646, -0.063478, 0.12394, -0.50817, 0.98204, -1.1936, 0.80286, -0.24333, 0.0, 0.0),
    10: (-0.66197, -0.22602, 0.33247, -0.54274, 0.63812, -0.50941, 0.25864, -0.075192, 0.0093927, 0.0),
    11: (1.8999, 0.052207, -0.058328, 0.08905, -0.11326, 0.087013, -0.038838, 0.010222, -0.001352, 0.0),
    12: (-1.1217, 0.20473, -0.42124, 0.54713, -0.50371, 0.32026, -0.13213, 0.031439, -0.0032013, 0.0),
    13: (90.0, 0.085404, -0.16807, 0.18473, -0.21665, 0.16521, -0.073307, 0.018649, -0.0025231, 0.0001401),
    14: (-99.0, -0.025004, 0.16767, -0.24499, 0.16546, -0.065235, 0.016131, -0.0024826, 0.00021818, -8.3777e-06),
    15: (-0.0362, -0.23073, 0.066658, 0.042812, -0.05918, 0.027108, -0.0061827, 0.00072024, -3.6416e-05, 3.1604e-07),
    16: (-0.98486, -0.3363, 0.20009, -0.091646, 0.0289, -0.006179, 0.00087635, -7.9575e-05, 4.3105e-06, -1.1036e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.116, 0.75, 1.532),  # 1
    (7.523, 0.602, None),
    (-255.102, 0.45, 1.686),
    (45.66, 0.27, None),
    (0.0, -0.07, None),  # 5
    (3.494, 0.923, 1.532),
    (-1.478, -0.03, None),
    (0.0, 0.05, None),
    (2.944, 0.35, 1.614),
    (1.64, 0.42, None),  # 10
    (-8.374, 0.944, 1.532),
    (-1.369, 0.02, None),
    (83.81, 0.35, 1.686),
    (13.376, 0.367, None),
    (2.469, 0.35, 1.686),  # 15
    (1.2, 0.5, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.395, None),  # 18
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
