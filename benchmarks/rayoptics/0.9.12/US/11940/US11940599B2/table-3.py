"""Telephoto lens, 8 elements, 14 mm, f/2.955. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 4.74086

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.364, -8.82e-17, 3.59e-16, -3.68e-16, 1.58e-17, 1.81e-16, -1.2e-16, 3.46e-17, -4.77e-18, 2.58e-19),
    5: (-0.919, 0.00587, 0.00381, -0.00176, 0.000391, -5.17e-05, 4.16e-06, -1.99e-07, 5.22e-09, -5.78e-11),
    6: (-6.99, 0.00645, 0.00934, -0.00417, -0.000371, 0.00125, -0.000661, 0.000174, -2.33e-05, 1.26e-06),
    7: (-59.0, 0.00144, 0.0151, -0.00165, -0.0229, 0.0303, -0.0182, 0.00591, -0.00101, 7.26e-05),
    8: (-20.7, -0.00675, 0.0354, -0.0452, 0.0339, -0.0138, 0.0031, -0.00039, 2.58e-05, -6.97e-07),
    9: (14.2, -0.00144, -0.00172, 0.000505, -5.36e-05, 2.35e-06, 6.36e-09, -4.73e-09, 1.73e-10, -2.08e-12),
    10: (9.33, -0.0183, -0.0103, 0.00857, -0.00739, 0.00409, -0.0015, 0.000343, -4.22e-05, 2.12e-06),
    11: (-15.3, -1.05e-19, 2.44e-30, -3.58e-41, 3.27e-52, -1.81e-63, 5.54e-75, -7.14e-87, 5.66e-106, -6.51e-118),
    12: (-59.0, -0.0221, 0.00285, -0.000245, 1.48e-05, -5.93e-07, 1.51e-08, -2.32e-10, 1.97e-12, -7.03e-15),
    13: (-58.5, -0.0203, 0.0015, -5.34e-05, 1.12e-06, -1.49e-08, 1.26e-10, -6.69e-13, 2.05e-15, -2.76e-18),
    14: (20.9, -7.54e-17, -2.49e-17, 9.35e-17, -1.28e-16, 9.16e-17, -3.78e-17, 9.05e-18, -1.17e-18, 6.27e-20),
    15: (10.9, -3.17e-15, 2.04e-14, -4.53e-14, 4.98e-14, -3.08e-14, 1.13e-14, -2.42e-15, 2.82e-16, -1.37e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 3.4, 1.722),  # 1
    (0.0, 3.4, 1.722),
    (0.0, 1.0, None),
    (3.0302, 1.8439, 1.536),
    (-5.3918, 0.3077, None),  # 5
    (-6.6853, 0.5664, 1.667),
    (-27.5488, 0.1431, None),
    (-5.2819, 0.5655, 1.546),
    (6.1771, 0.3291, None),
    (26.6227, 0.23, 1.667),  # 10
    (7.1487, 1.3068, None),
    (5.8551, 0.23, 1.536),
    (5.7679, 1.5328, None),
    (20.4602, 0.4405, 1.667),
    (-28.2926, 1.0, None),  # 15
    (0.0, 0.21, 1.518),
    (0.0, 3.7736, None),  # 17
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
lens = build(ROWS, angle=10.405)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
