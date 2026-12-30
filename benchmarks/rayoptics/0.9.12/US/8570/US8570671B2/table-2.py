"""Camera lens, 7 elements, 16.11 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.81  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.0, 3.23e-05, 4.9e-07, -9.54e-09, 1.59e-10),
    11: (-0.59, 7.74e-05, -5.1e-07, 1.96e-09, 2.55e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (21.664, 1.2, 1.6023),  # 1
    (8.458, 2.55, None),
    (16.596, 1.0, 1.60757),
    (10.613, 4.63, None),
    (37.026, 2.74, 1.90366),  # 5
    (-57.551, 0.1, None),
    (14.1, 1.0, 1.84589),
    (10.552, 3.41, None),
    (0.0, 1.6, None),
    (24.658, 4.3, 1.75552),  # 10
    (-12.868, 1.22, None),
    (-23.779, 0.7, 1.78191),
    (18.049, 2.01, None),
    (-292.39, 3.24, 1.62203),
    (-12.888, 19.92, None),  # 15
    (0.0, 2.92, 1.5168),
    (0.0, 0.5, None),  # 17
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
