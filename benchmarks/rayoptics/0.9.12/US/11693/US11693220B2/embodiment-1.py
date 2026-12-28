"""US11693220B2/embodiment-1: miniature camera lens, 8 elements, 8.304 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 8.304 / 2.4
HALF_FIELD = 20.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.462, None),  # 1: stop
    (3.334, 0.7, (1.5444, 55.82)),
    (15.581, 0.069, None),
    (14.903, 0.33, (1.661, 20.53)),
    (6.205, 0.045, None),  # 5
    (3.609, 0.738, (1.5444, 55.82)),
    (8.879, 0.919, None),
    (-6.52, 0.35, (1.64, 23.54)),
    (-12.666, 0.29, None),
    (5.47, 0.315, (1.5661, 37.71)),  # 10
    (5.603, 0.668, None),
    (-9.039, 0.496, (1.5444, 55.82)),
    (-8.92, 0.205, None),
    (-10.248, 0.871, (1.661, 20.53)),
    (-7.065, 0.909, None),  # 15
    (-18.0, 0.5, (1.5346, 55.69)),
    (5.526, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.79, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.092053, -6.3336e-04, -5.1513e-05, 1.0567e-05, 2.2687e-06, -4.7212e-07, -1.7249e-07, 1.2273e-07),
    3: (55.918, -2.385e-04, -5.9919e-05, -1.7296e-05, -2.341e-06, -3.1551e-07, -1.6548e-07, -3.9241e-08),
    4: (-1.4663, -5.84e-05, 9.0283e-06, 5.3082e-06, 7.2157e-07, 1.5126e-07, 8.5684e-08, -5.506e-08),
    5: (-0.98191, -4.0596e-04, -1.104e-04, -7.8433e-07, 3.9355e-06, 8.3315e-08, -3.2579e-07, 3.4773e-08),
    6: (0.24185, 1.2242e-03, 2.3942e-04, -1.0143e-05, -7.9788e-06, -8.2353e-08, 3.7005e-08, -5.2139e-07),
    7: (-10.734, -2.1085e-03, -5.6765e-04, -7.7958e-05, -1.8084e-05, -7.1717e-06, -2.1592e-06, 3.6505e-07),
    8: (5.7083, -1.5479e-03, -8.7898e-04, -3.9996e-05, -2.2688e-05, -7.7528e-06, 8.7677e-07, 1.6106e-06),
    9: (5.7448, -1.7071e-04, -2.7392e-04, -2.6907e-04, -3.69e-05, 4.0918e-07, 1.5399e-06, 1.0239e-06),
    10: (-19.18, -1.6546e-03, -2.6764e-04, 1.4563e-05, 4.7347e-05, 1.4379e-05, -2.6687e-07, -4.1967e-06),
    11: (-19.1, -1.739e-03, -2.7065e-04, 3.634e-04, 1.2443e-04, 1.685e-05, -2.1243e-07, -2.1385e-08),
    12: (20.474, -7.1417e-03, -2.8637e-03, -2.4511e-04, -5.9776e-06, -1.3172e-05, -1.248e-06, 4.9821e-06),
    13: (6.9106, -2.2442e-03, -1.2424e-03, -4.3533e-04, -6.4475e-05, 9.7209e-06, 5.6563e-06, 4.3491e-07),
    14: (15.303, -9.0628e-03, -1.9232e-03, -5.4711e-04, -3.7088e-05, -2.8352e-06, 1.0413e-06, 2.1219e-06),
    15: (3.5113, 1.1727e-04, -2.3265e-03, 4.1884e-05, 1.5758e-05, 2.2835e-06, 2.7443e-07, -8.2429e-09),
    16: (24.971, -1.706e-02, 1.6723e-03, 8.5715e-06, -1.8086e-06, -1.0288e-08, 8.1462e-09, -4.1476e-10),
    17: (-17.741, -1.5406e-02, 6.9547e-04, -7.8798e-06, -2.8901e-06, -1.5838e-07, 5.6251e-09, 2.0758e-09),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
