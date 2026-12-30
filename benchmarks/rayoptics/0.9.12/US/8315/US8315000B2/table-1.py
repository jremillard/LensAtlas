"""Miniature camera lens, 4 elements, 4.8 mm, f/2.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (4.55767, -0.026088, -0.00484268, -0.00429967, 0.0010672, 0.0),
    3: (1.0006, -9.8811e-05, 0.00446523, -0.00309313, 0.000481011, 0.0),
    4: (-1.40836, -0.0297755, 0.0145993, -0.00177521, 7.829e-06, 0.0),
    5: (-3.01554, -0.00965458, 0.00611979, 0.000432172, -0.000219381, 0.0),
    6: (-3.02381, 0.0319368, -0.0112073, 0.00204566, -7.52e-07, 0.0),
    7: (-3.81636, -0.0219406, 0.00427939, -0.000496682, -1.9336e-05, 2.4484e-05),
    8: (-2.90692, -0.0459317, 0.00602061, -0.000749311, 9.9091e-05, -8.211e-06),
    9: (-4.79783, -0.0264088, 0.00390884, -0.000558339, 4.7373e-05, -1.93e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (6.709, 1.18, 1.58913),
    (-2.72, 0.1, None),
    (5.918, 0.6, 1.80543),
    (2.209, 0.82, None),  # 5
    (-5.092, 1.33, 1.53175),
    (-1.406, 0.1, None),
    (4.022, 0.84, 1.53175),
    (1.233, 1.0, None),
    (0.0, 0.1, 1.5163),  # 10
    (0.0, 0.72, None),  # 11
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
