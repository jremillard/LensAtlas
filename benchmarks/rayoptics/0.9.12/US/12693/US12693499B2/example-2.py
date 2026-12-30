"""Camera lens, 8 elements, 3.847 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.026, 0.000193868, -1.20096e-05, 2.82312e-07, -3.50854e-09, 1.78853e-11),
    2: (-0.843, 0.0017151, 4.473e-05, 3.86236e-07, -7.34345e-09, 5.87715e-09),
    14: (-0.821, -0.00149667, 2.39402e-05, -4.58026e-06, 2.19582e-07, -2.57041e-09),
    15: (0.0, -0.000535677, -7.88816e-06, 1.7152e-07, 1.98839e-08, 8.46998e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (21.392, 1.122, 1.768),  # 1
    (3.993, 5.262, None),
    (-8.71, 3.273, 1.55),
    (-17.131, 0.25, None),
    (17.734, 1.895, 1.911),  # 5
    (-41.865, 1.15, None),
    (0.0, 1.503, None),
    (11.912, 1.712, 1.569),
    (-22.557, 0.069, None),
    (9.925, 2.505, 1.593),  # 10
    (-10.028, 0.005, 1.517),
    (-10.028, 0.54, 1.87),
    (23.038, 2.318, None),
    (10.183, 2.87, 1.619),
    (57.541, 0.798, None),  # 15
    (0.0, 0.3, 1.517),
    (0.0, 2.45, None),  # 17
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
