"""Projection lens, 6 elements, 16.557 mm, f/1.440. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, 4.67946e-05, -6.31374e-07, 3.68872e-09, -3.04954e-12, -8.57749e-14, 4.32472e-16, -6.2864e-19),
    3: (-0.414478, 1.92928e-05, -4.48132e-07, -8.94763e-09, 2.12877e-10, -2.05908e-12, 9.32012e-15, -1.58058e-17),
    13: (0.0, -1.73053e-05, 6.71173e-08, -1.46541e-09, 1.50715e-11, -1.19267e-13, 4.73305e-16, -7.88595e-19),
    14: (0.0, -6.84077e-06, 1.86294e-07, -2.6411e-09, 1.8659e-11, -9.57962e-14, 2.78992e-16, -3.76813e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (-70.5, 2.0, 1.5251),
    (12.1, 11.23631, None),
    (0.0, 6.77, None),
    (59.87, 5.301, 1.7859),  # 5
    (-40.02, 19.69332, None),
    (0.0, 3.528, None),
    (500.0, 6.784, 1.4875),
    (-16.73, 2.0, 1.8467),
    (-187.81, 8.953, None),  # 10
    (76.26, 8.5, 1.5163),
    (-27.94, 0.1, None),
    (75.72, 4.655, 1.5251),
    (-52.99, 5.0, None),
    (0.0, 0.00019, None),  # 15
    (0.0, 24.5, 1.5168),
    (0.0, 5.84318, None),
    (0.0, -0.03, None),  # 18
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
