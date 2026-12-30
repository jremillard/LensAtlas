"""Wide-angle lens, 7 elements, 2.419 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.3405, -0.3662, 0.42852, -0.41184, 0.28785, -0.13329, 0.034837, -0.0038059, 0.0),
    2: (0.0, 0.40221, 0.9698, -7.5346, 31.097, -76.523, 119.04, -112.86, 59.162, -13.289),
    4: (0.0, 0.016067, -0.26937, 0.73578, 0.59391, -19.065, 79.482, -158.91, 156.61, -60.543),
    5: (0.0, 0.86854, -5.521, 21.446, -60.115, 117.45, -154.65, 129.74, -62.421, 13.069),
    6: (0.0, 0.93337, -5.2949, 18.803, -47.404, 81.232, -91.322, 63.813, -24.909, 4.127),
    7: (5.2438, 0.097947, -0.33239, -0.22134, 1.8164, -3.9178, 5.2297, -4.3606, 2.0031, -0.37764),
    8: (0.0, -0.15192, 0.39195, -1.543, 2.9974, -2.9447, 1.499, -0.33964, 0.0034893, 0.0076378),
    9: (0.0, -0.26103, 0.73102, -1.6825, 2.5422, -2.3586, 1.3372, -0.45364, 0.084774, -0.0067332),
    10: (0.0, -0.18229, 0.44853, -0.724, 0.81251, -0.65112, 0.36413, -0.13183, 0.027374, -0.0024648),
    11: (-6.4689, -0.10746, 0.18349, -0.1924, 0.071028, 0.048117, -0.070448, 0.035965, -0.0085988, 0.0007912),
    12: (0.0, 0.10043, -0.16285, 0.101, -0.081088, 0.062681, -0.035371, 0.012225, -0.0021915, 0.00015352),
    13: (0.0, -0.0016531, -0.070202, 0.035594, -0.0098497, 0.001092, 0.00026875, -0.00011717, 1.6298e-05, -8.2232e-07),
    14: (-6.0067, -0.20754, 0.11538, -0.060379, 0.026934, -0.0081822, 0.0015789, -0.0001857, 1.2151e-05, -3.3924e-07),
    15: (-4.238, -0.16449, 0.098893, -0.047807, 0.01619, -0.0035578, 0.00049153, -4.0855e-05, 1.8461e-06, -3.4308e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-12.42013, 0.329, 1.5438),  # 1
    (2.71392, 0.694, None),
    (0.0, 0.056, None),
    (17.48518, 0.627, 1.5438),
    (-1.74503, 0.03, None),  # 5
    (-24.05337, 0.558, 1.5438),
    (-3.39871, 0.1, None),
    (5.06567, 0.26, 1.67),
    (2.36528, 0.378, None),
    (13.84527, 0.775, 1.5438),  # 10
    (-1.61151, 0.05, None),
    (9.88014, 0.38, 1.67),
    (2.79334, 0.423, None),
    (1.38743, 0.38, 1.661),
    (0.94499, 0.6, None),  # 15
    (0.0, 0.21, 1.5168),
    (0.0, 0.232, None),  # 17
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
