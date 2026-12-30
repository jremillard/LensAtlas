"""Camera lens, 7 elements, 18.32 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (7.01177, 0.000170754, -3.4194e-07, 1.25705e-07, -2.19437e-09),
    13: (-2.16285, 0.000126506, 3.79544e-06, 8.67908e-08, -3.66733e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-35.692, 0.8, 1.58313),  # 1
    (20.888, 1.33, None),
    (-20.058, 0.8, 1.71736),
    (-68.248, 0.2, None),
    (17.593, 0.8, 1.76182),  # 5
    (9.64, 2.44, 1.83481),
    (-22.161, 1.52, None),
    (0.0, 1.0, None),
    (14.09, 3.1, 1.83481),
    (-9.782, 0.81, 1.6727),  # 10
    (12.779, 2.26, None),
    (-10.864, 1.2, 1.8061),
    (-12.678, 11.73, None),
    (0.0, 1.4, 1.5168),
    (0.0, 0.499562, None),  # 15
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
