"""Miniature camera lens, 4 elements, 7.61 mm, f/3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-5.4216, -0.0049592, -0.0022853, -0.00033316, 2.1578e-05, -1.2996e-05, 0.0, 0.0),
    2: (602.6, -0.020597, -0.0011068, -0.0011442, 0.00086726, 0.00010308, 0.0, 0.0),
    4: (137.53, 0.0068602, 0.00094815, -0.0042875, 0.00087833, 0.0, 0.0, 0.0),
    5: (-112.73, 0.022762, 0.016598, 0.0027453, -0.00066723, -0.00061132, 1.2011e-06, 0.0),
    6: (-12.094, -0.044891, 0.0077084, 0.0022965, -0.0003365, -0.00050041, -0.00020815, -5.7838e-05),
    7: (-5.4493, -0.046837, 0.0062303, -0.0052626, 0.0013274, -0.00028733, -1.9688e-05, -8.257e-07),
    8: (-188.33, -0.00038483, 0.006092, -0.0033898, 0.00078709, -8.7256e-05, 8.7897e-06, -6.5551e-06),
    9: (966.59, 0.0016191, 0.0030625, 0.0004673, 5.3937e-05, 1.7622e-07, -1.081e-05, 4.9233e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.742, 1.903, 1.54),  # 1
    (-32.035, 0.262, None),
    (0.0, 0.085, None),
    (15.931, 1.803, 1.66),
    (5.561, 0.226, None),  # 5
    (2.2, 0.999, 1.54),
    (1.835, 0.172, None),
    (12.075, 0.999, 1.66),
    (-85.549, 1.662, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 1.0, None),  # 11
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
