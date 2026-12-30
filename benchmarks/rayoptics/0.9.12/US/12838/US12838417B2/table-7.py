"""Wide-angle lens, 6 elements, 2.26 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 0.00929, 0.0481, -0.103, 0.139, -0.0909, 0.0227),
    4: (0.0, 0.0342, 0.0962, -0.251, 0.396, -0.297, 0.0902),
    11: (0.0, -0.00646, 0.00296, -0.00112, 0.000245, -2.76e-05, 1.15e-06),
    12: (0.0, 0.00352, 0.00236, -0.000686, 0.000113, -9.59e-06, 2.79e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.783, 1.683, 1.911),  # 1
    (1.445, 1.057, None),
    (-22.342, 0.403, 1.667),
    (-9.961, 0.25, None),
    (0.0, 0.25, None),  # 5
    (-9.186, 1.728, 1.749),
    (-2.126, 0.1, None),
    (5.873, 2.216, 1.55),
    (-3.056, 0.5, 1.986),
    (24.323, 0.1, None),  # 10
    (5.604, 2.049, 1.513),
    (-4.262, 0.148, None),
    (0.0, 0.21, 1.517),
    (0.0, 1.852, None),
    (0.0, 0.4, 1.517),  # 15
    (0.0, 0.055, None),  # 16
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
