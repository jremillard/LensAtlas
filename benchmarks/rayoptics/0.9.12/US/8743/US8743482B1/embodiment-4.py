"""Miniature camera lens, 6 elements, 4.14 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.15309, -0.0042775, 0.018209, -0.032768, -0.0033257, 0.041431, -0.034201, 0.0),
    3: (-1.0, -0.026696, -0.0016805, 0.0023401, -0.022775, -0.0038259, 0.0055021, 0.0),
    4: (-7.3151, 0.014295, 0.079031, -0.056588, 0.0018676, 0.011313, 0.0062382, 0.0),
    5: (3.0, 0.018706, 0.11065, -0.015591, -0.076547, 0.09271, -0.017416, 0.0),
    6: (-20.0, -0.095698, 0.0051539, -0.047372, 0.029776, -0.02309, 0.0052965, 0.0),
    7: (0.85448, -0.1125, 0.00025204, -0.023921, 0.0021476, -0.0011293, 0.0005397, 0.0),
    8: (-1.0, -0.045807, -0.044139, 0.030636, -0.020473, -0.029306, 0.031706, -0.0075426),
    9: (-5.3384, -0.11181, 0.01806, 0.0041047, -0.00094463, -0.0032449, 0.00079321, 0.00020537),
    10: (-1.8788, 0.16537, -0.16568, 0.099757, -0.02242, -0.0033583, 0.0019039, -0.00022274),
    11: (-1.9818, 0.11489, -0.062692, 0.0086971, 0.0059068, -0.00057602, -0.0009217, 0.00019183),
    12: (-20.0, -0.12342, 0.047176, -0.026687, 0.011912, -0.0028452, 0.00036197, -1.9971e-05),
    13: (-7.7416, -0.04634, 0.018239, -0.0061796, 0.0013706, -0.00018769, 1.3837e-05, -4.0281e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.338, None),  # 1
    (1.652, 0.582, 1.544),
    (9.473, 0.134, None),
    (-4.595, 0.25, 1.64),
    (-100.0, 0.283, None),  # 5
    (3.274, 0.365, 1.535),
    (3.967, 0.311, None),
    (-15.837, 0.775, 1.544),
    (-1.495, 0.1, None),
    (-0.919, 0.31, 1.64),  # 10
    (-1.099, 0.348, None),
    (-81.037, 0.864, 1.535),
    (1.636, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.281, None),  # 15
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
