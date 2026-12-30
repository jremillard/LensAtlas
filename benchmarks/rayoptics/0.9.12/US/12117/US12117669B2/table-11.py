"""Wide-angle lens, 4 elements, 1.72 mm, f/2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.085  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (32.3317, -0.0083962, -0.00043273, -8.1568e-05, 1.3488e-06, -1.0364e-05, -3.3871e-06, -6.6631e-06, -3.5021e-06, -3.9409e-06),
    2: (0.2082, -0.062359, -0.0048011, -0.0012519, -4.4485e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-88.0618, -0.11944, -0.02254, -0.0058288, -0.0022239, -0.00067478, -0.000217, -7.3423e-05, -2.4503e-05, -9.219e-06),
    4: (-4.6637, -0.22462, -0.011946, -0.0068134, -0.0011176, -0.00044667, -1.6033e-05, -5.1386e-05, 7.6049e-06, 6.1187e-06),
    5: (-87.6055, 0.023906, -0.0017438, 0.0010302, 0.00027985, 7.2779e-05, 8.3902e-05, 9.5905e-06, 1.613e-05, 1.5519e-05),
    6: (-0.7268, 0.067669, 0.041588, 0.012852, 0.0023058, -0.0011897, -0.00026273, 7.4655e-05, 0.00013544, 3.3281e-05),
    7: (-7.3587, -0.54558, 0.035448, 0.00025268, -0.00072025, 0.0016625, -0.00093401, 0.00037476, -0.00020119, 6.3095e-05),
    8: (-1.0, -2.6261, 0.44877, -0.13491, 0.050519, -0.01487, 0.0065559, -0.0025184, 0.00057537, -0.0003991),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.3435, 0.2953, 1.55),  # 1
    (7.3091, 0.1121, None),
    (2.2345, 0.22, 1.67),
    (1.5429, 0.0817, None),
    (4.1511, 0.99, 1.55),  # 5
    (-0.8018, 0.2948, None),
    (0.9449, 0.319, 1.64),
    (0.5145, 0.4705, None),
    (0.0, 0.231, 1.52),
    (0.0, 0.1307, None),  # 10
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
