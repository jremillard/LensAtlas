"""Telephoto lens, 8 elements, 15 mm, f/3.078. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 4.88056

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.453, 6.43e-17, -4.39e-16, 8.7e-16, -7.8e-16, 3.77e-16, -1.05e-16, 1.69e-17, -1.46e-18, 5.27e-20),
    5: (-0.944, 0.00605, 0.00224, -0.00103, 0.000242, -3.46e-05, 2.97e-06, -1.49e-07, 4.03e-09, -4.56e-11),
    6: (-7.31, -0.00382, 0.0464, -0.0582, 0.0414, -0.0175, 0.00439, -0.000632, 4.72e-05, -1.34e-06),
    7: (-49.3, -0.0102, 0.0545, -0.0622, 0.0276, 0.00374, -0.00872, 0.00359, -0.00066, 4.77e-05),
    8: (-21.3, -0.0128, 0.0526, -0.0609, 0.0407, -0.0152, 0.00321, -0.000383, 2.39e-05, -6.09e-07),
    9: (14.9, 0.00517, -0.00795, 0.00228, -0.000175, -2.1e-05, 5.17e-06, -4.19e-07, 1.59e-08, -2.39e-10),
    10: (29.8, -0.0261, -0.00157, -0.000245, -0.000346, 0.000897, -0.000734, 0.000251, -3.81e-05, 2.15e-06),
    11: (32.3, -1.14e-14, 2.51e-13, -1.42e-12, 3.64e-12, -4.91e-12, 3.6e-12, -1.32e-12, 1.59e-13, 1.49e-14),
    12: (10.8, -0.029, 0.0028, -0.000167, 7.1e-06, -2.18e-07, 4.66e-09, -9.38e-11, 1.18e-11, -1.72e-12),
    13: (-45.0, -0.00304, 0.00112, -6.38e-05, 1.73e-06, -2.7e-08, 2.56e-10, -1.61e-12, 7.15e-15, -1.78e-17),
    14: (6.02, -1.53e-14, 9.98e-14, -2.51e-13, 3.24e-13, -2.42e-13, 1.08e-13, -2.88e-14, 4.2e-15, -2.59e-16),
    15: (1.31, -1.37e-16, 4.8e-16, -6.94e-16, 4.94e-16, -1.92e-16, 4.21e-17, -5.14e-18, 3.15e-19, -7.15e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 3.4, 1.722),  # 1
    (0.0, 3.4, 1.722),
    (0.0, 0.5, None),
    (3.2118, 2.8977, 1.536),
    (-5.7208, 0.365, None),  # 5
    (-7.2351, 0.2502, 1.667),
    (-5.2107, 0.1416, None),
    (-2.9039, 0.3265, 1.645),
    (6.0096, 0.1927, None),
    (8.264, 0.3602, 1.667),  # 10
    (-14.2428, 0.5779, None),
    (-10.7083, 0.23, 1.667),
    (7.3717, 2.6847, None),
    (-5.1394, 3.0, 1.546),
    (-4.3808, 0.03, None),  # 15
    (0.0, 0.25, 1.518),
    (0.0, 0.6104, None),  # 17
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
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


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=9.589)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
