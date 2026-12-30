"""Dot projector lens, 4 lenses, 4.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.1283, 0.48361, -0.32341, 0.2607, -0.31058, -0.09535, 0.0, 0.0),
    2: (0.0, 0.4598, 4.4671, -41.977, 256.2, -1018.2, 2056.4, -1590.3),
    3: (0.0, -0.1967, 10.073, -657.09, 14866.0, -194360.0, 1302800.0, -3493500.0),
    4: (-21.8715, 2.4263, -4.4909, -137.88, 3015.2, -30798.0, 157200.0, -318350.0),
    5: (-60.0, -0.5671, 4.6274, -30.735, 176.18, -613.53, 1117.4, -817.9),
    6: (4.6484, 0.18892, -1.0114, 10.131, -51.681, 150.16, -224.35, 138.25),
    7: (2.395, 0.12243, -1.3146, 9.3104, -40.508, 93.836, -109.27, 50.13),
    8: (-0.3236, -0.00508, -0.10316, 0.2029, 0.14868, -2.2665, 3.962, -2.2084),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.8792, 0.5557, 1.6337),  # 1
    (3.5445, 0.6674, None),
    (-0.7276, 0.28, 1.6337),
    (1.2129, 0.4664, None),
    (-2.3466, 0.3157, 1.526),  # 5
    (-1.7694, 0.05, None),
    (-2.4112, 0.4948, 1.76),
    (-1.0141, -0.3642, None),
    (0.0, 0.0, None),  # 9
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
