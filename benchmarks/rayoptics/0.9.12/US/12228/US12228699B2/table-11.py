"""Telephoto lens, 7 elements, 30.9 mm, f/4.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 6.69316

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.44733, 0.00015397, 5.3814e-06, 1.3136e-07, 9.4562e-10, 8.3128e-11, 2.1504e-11, 2.2129e-12, -7.0435e-14, -8.0225e-14),
    5: (-7.8389, 0.00010797, 1.5024e-07, 2.8275e-07, 2.7428e-08, 1.4676e-09, 5.305e-11, -6.2149e-12, -1.1921e-12, 1.0117e-13),
    6: (99.0, -0.00019296, 1.1757e-05, 1.8509e-07, 1.1105e-08, 1.2581e-09, 1.3962e-10, 1.5276e-11, 9.7723e-13, 1.0704e-14),
    7: (0.15108, -0.0005402, -2.9744e-06, -5.7508e-07, 3.4314e-08, 5.2191e-09, 4.6523e-10, 4.2533e-12, -4.5167e-12, -3.8053e-13),
    8: (0.37211, -0.00040178, 1.3631e-05, -3.3591e-07, -9.0677e-08, -7.5636e-09, -6.0163e-10, 2.2294e-11, 5.8538e-12, -1.3481e-13),
    9: (-62.207, 8.7551e-06, 6.8135e-05, -1.7282e-06, -4.6886e-07, 1.5444e-08, 1.2137e-08, -1.5052e-09, 1.6873e-10, -5.4027e-12),
    11: (0.42974, -0.00059912, 1.5161e-05, -3.5285e-06, -7.2565e-07, -2.0232e-07, -4.7674e-08, 6.1783e-10, 3.0882e-10, 1.245e-12),
    12: (-7.3973, -0.0015743, -2.4746e-05, -9.7312e-06, -3.2992e-06, -3.9745e-07, 3.9234e-08, -6.7656e-11, -2.79e-11, -1.6919e-12),
    13: (-24.785, -0.00044688, -6.6957e-05, -2.1472e-05, 3.3558e-06, -7.0986e-07, 6.0399e-08, -7.3599e-11, -9.2151e-12, -2.6592e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 5.5, 1.723),  # 1
    (0.0, 5.5, 1.723),
    (0.0, 3.0, None),
    (5.83, 1.993, 1.534),
    (-70.76, 0.035, None),  # 5
    (249.32, 1.106, 1.646),
    (4.97, 0.948, None),
    (5.36, 1.599, 1.668),
    (-39.09, 0.074, None),
    (-100.72, 0.682, 1.641),  # 10
    (5.74, 1.561, None),
    (15.82, 1.0, 1.546),
    (16.96, 15.391, None),
    (0.0, 0.11, 1.519),
    (0.0, 2.499, None),  # 15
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
lens = build(ROWS, angle=5.935)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
