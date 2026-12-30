"""Miniature camera lens, 7 elements, 3.697 mm, f/1.901. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.94477

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.02214, -0.0025688, 0.12735, -0.50895, 1.2679, -1.9513, 1.9193, -1.1449, 0.36519, -0.043569),
    3: (-1000.8, -0.06393, 0.33725, -0.93354, 2.4736, -4.9425, 6.4827, -5.2618, 2.432, -0.49798),
    4: (-40.835, -0.06564, 0.36519, -1.6375, 5.76, -13.853, 21.309, -20.183, 10.703, -2.4253),
    5: (0.0, -0.14995, 0.071127, -0.053656, 0.26433, -0.87644, 1.0981, -0.56537, -0.030942, 0.1052),
    6: (0.0, -0.15927, -0.034245, -0.002412, 0.094958, -0.3118, 0.23068, 0.036062, -0.099425, 0.045321),
    7: (1000.0, -0.05186, -0.23449, 0.51822, -1.4362, 3.2544, -4.7706, 4.152, -1.9013, 0.34935),
    8: (-142.94, 0.053629, -0.11271, 0.051969, -0.00023679, 0.011423, -0.0080889, 0.0, 0.0, 0.0),
    9: (540020.0, -0.10705, 0.011826, -0.0038009, 0.0041876, -0.0053424, 0.0017392, 0.0, 0.0, 0.0),
    10: (0.0, -0.09334, 0.037379, -0.018611, 0.0047286, -0.00046576, -0.00071878, 0.0, 0.0, 0.0),
    11: (-970.42, -0.089021, 0.084352, -0.077703, 0.084215, -0.057475, 0.019947, -0.0027695, -0.00016929, 6.8775e-05),
    12: (-42.158, 0.087276, -0.30645, 0.4152, -0.3558, 0.18359, -0.054475, 0.0081384, -0.00041102, -2.3885e-06),
    13: (0.0, 0.029519, 0.0041265, -0.019047, 0.0065863, -0.00053606, -0.00023712, 5.6381e-05, -1.7852e-06, -2.1821e-07),
    14: (1.7644, -0.24788, 0.13019, -0.039403, 0.0072969, -0.00084176, 5.9001e-05, -3.6021e-06, 3.2338e-07, 3.2673e-10),
    15: (-0.64165, -0.28346, 0.16781, -0.079608, 0.02647, -0.0056056, 0.00069802, -4.4075e-05, 6.9678e-07, 3.7732e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.081, 0.264, 1.545),  # 1
    (0.0, 0.242, 1.545),  # 2: stop
    (-101.087, 0.031, None),
    (3.172, 0.255, 1.661),
    (2.011, 0.403, None),  # 5
    (84.723, 0.239, 1.64),
    (-44.234, 0.032, None),
    (-12.517, 0.813, 1.545),
    (1296.341, 0.089, None),
    (3.831, 0.339, 1.64),  # 10
    (5.18, 0.193, None),
    (1.954, 0.734, 1.535),
    (-152.254, 0.35, None),
    (9.130014951, 0.249, 2.104),
    (2.104973617, 0.196, None),  # 15
    (0.0, 0.11, 2.1042),
    (0.0, 0.486, None),  # 17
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
lens = build(ROWS, angle=37.915)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
