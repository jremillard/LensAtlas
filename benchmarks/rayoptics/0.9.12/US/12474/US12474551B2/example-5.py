"""US12474551B2/example-5: camera lens, 11 elements, 18.546 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 18.546 / 3.6
HALF_FIELD = 36.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.36022, 2.085, (1.58313, 59.38)),  # 1
    (9.25197, 3.669, None),
    (-31.59484, 0.81, (1.56888, 62.96)),
    (537.92734, 2.488, None),
    (35.16951, 1.796, (1.963, 24.11)),  # 5
    (-111.0553, 3.475, None),
    (0.0, 3.814, None),  # 7: stop
    (19.51556, 4.204, (1.51633, 64.14)),
    (-13.21528, 0.5, None),
    (-11.67052, 1.0, (1.85, 27.03)),  # 10
    (17.61845, 4.578, (1.497, 81.54)),
    (-15.80445, 0.1, None),
    (44.51838, 4.048, (1.8061, 40.73)),
    (-16.61682, 1.5, None),
    (-634.97462, 1.864, (1.98613, 16.48)),  # 15
    (-29.4164, 0.5, None),
    (-35.53399, 1.127, (1.8061, 40.73)),
    (14.7698, 7.214, None),
    (-191.61712, 4.325, (1.497, 81.54)),
    (-18.47225, 1.0, (1.98613, 16.48)),  # 20
    (-28.18261, 10.931, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.1, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    1: (0.0, 3.9544681e-04, 0.0, -9.2654555e-06, 0.0, 1.7592619e-07, 0.0, -2.202474e-09, 0.0, 1.53208e-11, 0.0, -3.6137738e-14, 0.0, -8.6045621e-17, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 4.893496e-04, 0.0, -8.8510431e-06, 0.0, 2.7708674e-08, 0.0, 6.0815122e-09, 0.0, -1.6321256e-10, 0.0, 1.459372e-12, 0.0, -8.7845997e-16, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -7.0986494e-05, 0.0, -2.7591792e-07, 0.0, -3.3583786e-09, 0.0, -1.2020311e-10, 0.0, -5.6545202e-13, 0.0, 1.8204328e-14, 0.0, -8.7032799e-16, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 1.7879423e-06, 0.0, -4.9857969e-07, 0.0, 3.9476877e-09, 0.0, -3.6346674e-10, 0.0, 7.6186077e-12, 0.0, -1.1614156e-13, 0.0, 3.6599854e-16, 0.0, 0.0, 0.0, 0.0),
    17: (0.0, -2.9889273e-05, -4.1423837e-06, 8.3705208e-07, 2.9406761e-08, -1.9545191e-08, -2.7305015e-10, 7.1340952e-11, 1.5362577e-11, 1.1329865e-12, 4.4955673e-13, -1.3958743e-14, -6.1242045e-15, -4.0735887e-16, -2.6127285e-16, -6.237941e-18, 5.5874907e-18, 4.4827051e-20),
    18: (0.0, -2.9558928e-05, 1.2884952e-05, -2.4143702e-06, 9.1245793e-08, 6.836064e-09, 4.3848372e-10, 1.4327101e-11, -2.5892224e-11, -9.9038189e-13, 6.7974942e-13, 1.3686358e-14, -1.1092248e-14, 5.1274988e-16, -2.8194732e-16, 4.783137e-17, -7.2644707e-18, 8.3868222e-19),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
