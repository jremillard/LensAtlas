"""Telephoto lens, 8 elements, 15 mm, f/3.125. RayOptics 0.9.12.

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
EPD = 4.80665

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.456, 3.22e-16, -1.32e-15, 2.04e-15, -1.6e-15, 7.1e-16, -1.87e-16, 2.87e-17, -2.39e-18, 8.29e-20),
    5: (-0.988, 0.00507, 0.00275, -0.0011, 0.000242, -3.33e-05, 2.81e-06, -1.4e-07, 3.78e-09, -4.28e-11),
    6: (-7.24, -0.000127, 0.0353, -0.0435, 0.0304, -0.0126, 0.00307, -0.000421, 2.85e-05, -6.54e-07),
    7: (-49.5, -0.0101, 0.0473, -0.0363, -0.0121, 0.0368, -0.0247, 0.00805, -0.00133, 8.94e-05),
    8: (-21.3, -0.0106, 0.0491, -0.0595, 0.0408, -0.0155, 0.00331, -0.000398, 2.51e-05, -6.46e-07),
    9: (14.8, 0.00627, -0.00887, 0.0026, -0.00024, -1.31e-05, 4.56e-06, -3.9e-07, 1.51e-08, -2.3e-10),
    10: (29.9, -0.0302, 0.0115, -0.0186, 0.0139, -0.00562, 0.00108, -5.08e-05, -1.06e-05, 1.09e-06),
    11: (33.5, 2.25e-14, -2.29e-13, 1.02e-12, -2.5e-12, 3.67e-12, -3.28e-12, 1.76e-12, -5.15e-13, 6.36e-14),
    12: (10.5, -0.0272, 0.00251, -0.000135, 5.06e-06, -1.36e-07, 2.55e-09, -2.6e-11, -1.2e-12, 1.76e-13),
    13: (-42.6, -0.00166, 0.00111, -6.65e-05, 1.78e-06, -2.49e-08, 1.76e-10, -6.05e-13, 2.34e-15, -1.27e-17),
    14: (6.56, 3.43e-15, -6.18e-15, -1.67e-14, 5.23e-14, -5.63e-14, 3.13e-14, -9.64e-15, 1.57e-15, -1.06e-16),
    15: (1.87, -3.39e-15, 1.17e-14, -1.64e-14, 1.21e-14, -5.2e-15, 1.35e-15, -2.08e-16, 1.76e-17, -6.27e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 3.5, 1.722),  # 1
    (0.0, 3.5, 1.722),
    (0.0, 1.0, None),
    (3.1942, 2.5585, 1.536),
    (-5.5352, 0.3354, None),  # 5
    (-6.9172, 0.2405, 1.667),
    (-9.4608, 0.1103, None),
    (-3.8543, 0.3338, 1.645),
    (6.0879, 0.1963, None),
    (8.3928, 0.3993, 1.667),  # 10
    (-18.8119, 0.5607, None),
    (-13.3268, 0.23, 1.536),
    (6.5859, 3.2485, None),
    (-9.1645, 2.7139, 1.546),
    (-5.9747, 1.0, None),  # 15
    (0.0, 0.21, 1.518),
    (0.0, 0.754, None),  # 17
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
lens = build(ROWS, angle=9.681)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
