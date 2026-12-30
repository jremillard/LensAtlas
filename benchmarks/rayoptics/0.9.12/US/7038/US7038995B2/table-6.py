"""Blu-ray type disc lens with corrector, 4 elements, NA 0.85, 410 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 410.0  # nm
STOP = 5
EPD = 0.031  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-324.946662, 0.0447672, 0.00957027, 0.0113985, -0.00867886, 0.00180116, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -0.0049029, 0.00404106, 0.0253524, 0.0104942, 0.0072269, -4.36589e-11, -1.87935e-11, -8.24192e-12, 0.0),
    3: (0.0, -0.000149581, -3.48942e-05, 0.000323753, 5.65503e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.439915, 0.00111554, 0.000338402, 5.16269e-05, -4.97864e-06, 5.48935e-05, -1.19397e-05, 0.0, 0.0, 0.0),
    6: (-0.532727, 0.00378419, 0.00127353, 0.00159295, -0.00338359, 0.00244551, -0.000645421, -9.09806e-05, 4.2038e-05, -4.80973e-08),
    8: (0.0, 0.26739, -0.565493, 0.561032, -0.230571, 0.0154731, 1.19854e-15, 2.10943e-15, 6.62246e-16, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-10.97723, 1.0, 1.7272),  # 1
    (4.10804, 5.498, None),
    (-8.28963, 1.5, 1.60449),
    (-3.98941, 5.0, None),
    (0.0, 0.0, None),  # 5
    (1.44232, 1.143, 1.76781),
    (0.0, 1.199, 1.80304),
    (-6.92233, 0.47, None),
    (0.0, 0.1, 1.62),  # 9
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
out["objective"] = focal_length(build(ROWS[5:8], first=6))
print(json.dumps(out))
