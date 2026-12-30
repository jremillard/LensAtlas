"""Miniature camera lens, 5 elements, 2.667 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.447386, -0.0181007, -0.0875315, 0.209152, -0.0267436, -1.04099, 0.656942, 0.406723),
    2: (-12.9378, 0.115721, 0.0498721, -0.578101, 0.327185, 0.0, 0.0, 0.0),
    4: (-73.3678, 0.025976, 0.612836, -2.17969, 2.05772, -0.267839, 0.0, 0.0),
    5: (-7.12174, 0.035261, 0.509954, -1.28842, 0.534086, 1.52614, -2.08532, 0.723775),
    6: (-63.8542, -0.149299, 0.137209, -0.0592824, 0.237729, 0.534039, -0.50984, -0.0811985),
    7: (23.4986, -0.134187, 0.00755583, -0.169081, 0.202289, 0.395223, -0.482523, 0.557866),
    8: (0.0, -0.00412691, -0.0107456, 0.067257, -0.146952, -0.00432319, 0.0685119, -0.0124249),
    9: (-3.83778, -0.169448, 0.288583, -0.15529, 0.0046243, 0.0219213, -0.00171177, -0.00293449),
    10: (73.6028, -0.128266, 0.037062, 0.00207132, -0.00144238, -3.1131e-05, 5.57874e-05, -1.9487e-05),
    11: (-6.80767, -0.116831, 0.050371, -0.0173617, 0.0026532, -0.000140744, -2.14154e-06, 1.17604e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.67161, 0.35, 1.544),  # 1
    (-4.18918, 0.02, None),
    (0.0, 0.022, None),
    (2.99021, 0.2, 1.636),
    (1.14049, 0.281, None),  # 5
    (6.14331, 0.324, 1.544),
    (-7.09446, 0.452, None),
    (-2.93867, 0.463, 1.544),
    (-0.78418, 0.267, None),
    (-25.32207, 0.311, 1.582),  # 10
    (0.89747, 0.389, None),
    (0.0, 0.175, 1.517),
    (0.0, 0.247, None),  # 13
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
