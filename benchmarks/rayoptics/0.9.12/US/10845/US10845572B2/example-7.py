"""Camera lens, 6 elements, 15.7 mm, f/3.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.78  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 0.000271502, 9.04308e-06, -6.14012e-07, 5.78048e-08, -2.15199e-09, 3.93607e-11),
    10: (0.0, 0.000577816, -3.98329e-06, 0.0, 0.0, 0.0, 0.0),
    11: (5.29089, 0.00101998, 1.03128e-05, -3.03249e-08, 1.61176e-09, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.742, 0.7, 1.58313),  # 1
    (11.85, 2.46, None),
    (-12.492, 0.6, 1.5927),
    (9.512, 2.46, 1.83481),
    (-16.061, 1.1, None),  # 5
    (0.0, 1.2, None),
    (10.604, 2.97, 1.83481),
    (-7.496, 0.5, 1.6727),
    (12.03, 1.43, None),
    (-14.261, 1.0, 1.9027),  # 10
    (-17.022, 10.301, None),
    (0.0, 1.4, 1.51633),
    (0.0, 0.699637, None),  # 13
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
