"""Camera lens, 5 elements, 19 mm, f/3.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.95  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.62152, 0.00029, 2e-05, 0.0, 0.0),
    6: (0.0, 0.00193, 2e-05, -2e-05, 0.0),
    7: (0.0, 0.00094, 0.0001, -3e-05, 0.0),
    8: (0.0, -0.00303, 2e-05, 0.0, 0.0),
    9: (0.0, -0.00022, -1e-05, -2e-05, 0.0),
    10: (0.0, -0.00252, 2e-05, -3e-05, 0.0),
    11: (0.0, -0.00654, -0.0003, 4e-05, 0.0),
    12: (0.0, -0.00401, -0.00023, 0.0001, -1e-05),
    13: (0.0, -0.00697, 0.00029, 6e-05, 0.0),
    14: (0.0, -0.00713, 0.00029, 4e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.0, 5.5, 1.723),
    (0.0, 5.5, 1.723),
    (0.0, 3.0, None),
    (4.61, 2.218, 1.534),  # 5
    (-10.08, 0.113, None),
    (-9.3, 0.3, 1.615),
    (4.79, 0.89, None),
    (7.54, 1.067, 1.671),
    (74.15, 0.1, None),  # 10
    (5.45, 1.071, 1.615),
    (3.82, 2.815, None),
    (4.62, 0.506, 1.534),
    (4.65, 5.563, None),
    (0.0, 0.21, 1.519),  # 15
    (0.0, 3.148, None),  # 16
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
