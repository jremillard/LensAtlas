"""Camera lens, 7 elements, 14.2 mm, f/2.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.71  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    5: (-0.60618, 0.00083, 5e-05, 0.0, 0.0, 0.0, 0.0),
    6: (-1.21584, 0.00163, -1e-05, 0.0, 0.0, 0.0, 0.0),
    7: (-99.0, -0.00274, 0.00053, 0.0, 0.0, 0.0, 0.0),
    8: (0.28176, -0.00563, 0.00041, -3e-05, 1e-05, 0.0, 0.0),
    9: (0.46564, -0.00452, 0.00079, -2e-05, 0.0, 0.0, 0.0),
    10: (22.60935, -0.00675, 0.00135, 1e-05, 6e-05, 1e-05, -1e-05),
    11: (96.09024, -0.00523, 0.00017, 0.0004, -1e-05, 1e-05, -1e-05),
    12: (0.3052, -0.00799, 0.00253, 0.00079, 0.00024, -0.00014, 0.0),
    13: (-1.50913, -0.01552, 0.00268, 0.00176, 0.0, 1e-05, 0.0),
    14: (-53.32311, -0.00524, 0.00136, 0.00011, 0.00034, 2e-05, -2e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.0, 2.2, 1.723),
    (0.0, 2.2, 1.723),
    (0.0, 1.65, None),
    (3.57, 1.764, 1.537),  # 5
    (-10.41, 0.109, None),
    (-49.07, 0.662, 1.646),
    (2.94, 1.053, None),
    (3.42, 0.775, 1.679),
    (73.66, 0.188, None),  # 10
    (43.58, 0.869, 1.646),
    (2.96, 0.704, None),
    (6.34, 0.416, 1.537),
    (10.77, 2.001, None),
    (0.0, 0.21, 1.519),  # 15
    (0.0, 4.345, None),  # 16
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
