"""Miniature camera lens, 5 elements, 3.98 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -0.05939, -0.0032894, -0.0057245, 0.00029888, 0.0, 0.0),
    3: (0.0, -0.015994, -0.0075062, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -0.030586, -0.0027023, 0.0039594, -0.0022081, 0.0, 0.0),
    5: (0.0, -0.080308, -0.015157, 0.0071354, -0.0074399, 0.0, 0.0),
    6: (0.0, 0.0019525, -0.014559, 0.011328, -0.0045401, 0.0, 0.0),
    7: (0.0, -0.012034, -0.012424, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 0.042205, 0.0069982, -0.044999, 0.028235, -0.009073, 0.0),
    9: (-5.5298, -0.035237, 0.05777, -0.02613, 0.0062679, -0.00066199, 0.0),
    10: (0.0, -0.093297, 0.028431, -0.0035119, 0.00012193, -4.0383e-07, 0.0),
    11: (-5.378, -0.065603, 0.027662, -0.0085024, 0.0016226, -0.00016506, 6.5402e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (-2500.0, 0.736, 1.544),
    (-2.513, 0.04, None),
    (2.81, 0.4, 1.651),
    (1.544, 0.187, None),  # 5
    (2.446, 0.801, 1.544),
    (5.089, 0.645, None),
    (-4.282, 0.757, 1.544),
    (-0.966, 0.059, None),
    (4.007, 0.5, 1.544),  # 10
    (0.822, 0.426, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.84, None),  # 13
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
