"""Projection lens, 7 elements, 19.5039 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.98  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    11: (-0.421482, -0.00034, 1.39e-06, 1.34e-07, -2.26e-09, 1.58e-11, -5.02e-14, 0.0),
    12: (0.87712, -0.000294, 2.14e-06, 1.17e-07, -2.09e-09, 1.72e-11, -6.77e-14, 0.0),
    15: (-0.106967, -0.000387, -4.7e-06, 5e-08, 1.71e-09, -1.67e-10, 4.28e-12, -3.64e-14),
    16: (0.0, -0.00021, -1.3e-05, 1.81e-07, -2.69e-09, 3.71e-11, 4.87e-13, -1.17e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.687284, 6.184, 1.801),  # 1
    (85.115112, 2.049, None),
    (-200.564989, 0.85, 1.548),
    (7.621756, 5.264, None),
    (0.0, 1.093, None),  # 5
    (-11.617984, 1.716, 1.762),
    (15.162842, 5.102, 1.772),
    (-15.807298, 0.222, None),
    (22.212781, 6.0, 1.772),
    (-29.263385, 3.269, None),  # 10
    (-25.376039, 0.982, 1.531),
    (-25.150658, 1.2, None),
    (0.0, 17.5, 1.517),
    (0.0, 0.15, None),
    (15.676727, 2.266, 1.492),  # 15
    (19.526936, 0.821, None),
    (0.0, 0.7, 1.517),
    (0.0, -0.3489521, None),  # 18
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
