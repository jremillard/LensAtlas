"""US10139588B2/example-3: wide-angle lens, 10 elements, 5.165 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 5.165 / 2.45
HALF_FIELD = 47.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.86482, 2.008, (1.85001, 42.99)),  # 1
    (10.2924, 4.515, None),
    (142.90293, 2.0, (1.61881, 63.86)),
    (8.66311, 2.904, None),
    (35.02666, 4.221, (1.5611, 43.53)),  # 5
    (-21.25122, 1.006, None),
    (39.09856, 1.0, (1.85, 42.99)),
    (9.16261, 2.798, None),
    (17.86446, 8.599, (1.64086, 34.23)),
    (-18.20077, 5.976, None),  # 10
    (0.0, 1.5, None),  # 11: stop
    (389.87494, 3.027, (1.51999, 64.2)),
    (-16.18535, 0.2, None),
    (-127.80455, 6.463, (1.819, 25.89)),
    (21.45568, 0.509, None),  # 15
    (17.45339, 5.272, (1.54023, 63.48)),
    (-9.22667, 1.0, (1.85, 22.5)),
    (-19.0416, 0.2, None),
    (26.10366, 3.33, (1.58313, 59.44)),
    (-26.75806, 5.0, None),  # 20
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 5.344, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, -2.7755576e-18, 1.4610664e-03, -2.7723929e-04, -1.365717e-05, 2.7930283e-05, -7.8794883e-06, 7.151713e-08, 3.2915481e-07, -3.8846595e-08, -5.067457e-09, 1.1242084e-09, 1.6837453e-11, -1.4578646e-11, 3.996889e-13, 9.2032503e-14, -4.6011408e-15, -2.2982974e-16, 1.4772293e-17),
    4: (0.0, 3.0493186e-18, 1.700577e-03, -8.4748836e-04, 3.3089179e-04, -5.6010079e-05, -1.2126538e-05, 5.5159877e-06, -2.0579804e-07, -1.7552362e-07, 2.1498849e-08, 2.3614635e-09, -5.2896838e-10, -4.166261e-12, 5.7256864e-12, -2.0062331e-13, -2.319821e-14, 1.4072985e-15, -5.1006908e-18),
    19: (0.0, -8.6736174e-20, -2.8963501e-05, -4.3558855e-05, 8.1274456e-06, 2.355983e-06, -1.0709141e-06, 2.5194293e-08, 4.2080429e-08, -3.9549062e-09, -8.806926e-10, 1.0758949e-10, 1.1742108e-11, -1.3849913e-12, -1.0518411e-13, 8.8404388e-15, 5.7680959e-16, -2.2492003e-17, -1.4165565e-18),
    20: (0.0, -1.7347235e-19, 1.0690511e-05, 2.3982877e-05, -1.1463123e-05, 1.3557914e-06, 3.1515873e-07, -5.1437222e-08, -9.0035279e-09, 6.7431504e-10, 2.6707026e-10, 8.018334e-13, -5.8471114e-12, -1.0837299e-13, 7.7153016e-14, 1.0119051e-15, -5.3806179e-16, -3.0270889e-18, 1.5165496e-18),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
