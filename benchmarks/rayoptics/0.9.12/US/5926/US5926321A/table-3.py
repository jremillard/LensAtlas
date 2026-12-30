"""Eyepiece, 6 elements, 21.62 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-13.34598, -4.708608e-06, 1.306524e-07, 6.222581e-11, -1.615528e-12),
    6: (-414339.1, -2.340399e-05, 6.35461e-08, 2.807194e-10, -1.45533e-12),
    7: (548.5979, 4.669699e-05, 1.637019e-07, -2.126294e-09, 3.262974e-12),
    8: (-3.475104, 8.52946e-05, 4.682498e-08, -1.650631e-09, 2.153772e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 10.0, None),  # 1
    (-83.3874, 1.178085, 1.80518),
    (-101.5613, 4.911443, 1.83481),
    (-24.50339, 0.1973921, None),
    (-71.52993, 1.415256, 1.80518),  # 5
    (-1072.932, 0.1991061, None),
    (576.4792, 1.495441, 1.804),
    (-51.74215, 0.1961301, None),
    (30.16041, 16.39692, 1.88067),
    (-45.23118, 1.446452, 1.92286),  # 10
    (28.08398, 9.164111, None),  # 11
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
