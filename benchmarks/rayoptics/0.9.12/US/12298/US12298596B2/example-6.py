"""Projection lens, 6 elements, 16.519 mm, f/1.440. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, 4.00667e-05, -5.13982e-07, 3.32289e-09, -4.53054e-12, -7.66198e-14, 4.46135e-16, -7.4657e-19),
    3: (-0.607331, 4.69705e-05, -4.51513e-07, -6.76089e-09, 2.07723e-10, -2.15824e-12, 9.84137e-15, -1.57352e-17),
    13: (0.0, -2.08627e-05, 7.53415e-08, -2.00515e-09, 1.56133e-11, -1.09577e-13, 4.80053e-16, -9.38973e-19),
    14: (0.0, -7.93368e-06, 1.26599e-07, -2.67486e-09, 1.88509e-11, -9.24268e-14, 2.90255e-16, -4.56563e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (175.13, 3.5, 1.5251),
    (11.55, 16.91831, None),
    (0.0, 12.536, None),
    (37.17, 6.022, 1.8503),  # 5
    (-106.01, 6.02532, None),
    (0.0, 3.528, None),
    (54.85, 10.211, 1.4875),
    (-19.14, 2.0, 1.8467),
    (35.79, 5.649, None),  # 10
    (43.61, 7.782, 1.5163),
    (-27.61, 0.1, None),
    (55.06, 5.78, 1.5251),
    (-60.09, 5.0, None),
    (0.0, 0.00019, None),  # 15
    (0.0, 24.5, 1.5168),
    (0.0, 5.84218, None),
    (0.0, -0.023, None),  # 18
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
