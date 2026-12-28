"""US12455434B2/example-9: miniature camera lens, 8 elements, 7.76 mm, f/2.29. RayOptics 0.9.12.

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
EPD = 7.76 / 2.29
HALF_FIELD = 36.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.309, None),  # 1: stop
    (2.593, 0.703, (1.544, 56.44)),
    (8.42, 0.047, None),
    (3.846, 0.196, (1.671, 19.24)),
    (2.855, 0.223, None),  # 5
    (6.842, 0.68, (1.544, 56.44)),
    (18.77, 0.667, None),
    (-134.649, 0.31, (1.544, 56.44)),
    (248.25, 0.945, None),
    (-4.544, 0.381, (1.671, 19.24)),  # 10
    (-4.815, 0.031, None),
    (-9.971, 0.554, (1.535, 55.69)),
    (-48.49, 0.15, None),
    (6.719, 0.471, (1.535, 55.69)),
    (5.977, 0.173, None),  # 15
    (2.427, 0.714, (1.535, 55.69)),
    (2.05, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 1.444, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.7808466, 2.268785e-03, 4.86544e-03, -9.20706e-05, -6.510174e-03, 8.258374e-03, -4.947868e-03, 1.612984e-03, -2.745124e-04, 1.870803e-05),
    3: (0.0, -2.263194e-02, 4.623581e-02, -3.556409e-02, 8.867481e-03, 8.248093e-03, -8.521107e-03, 3.502395e-03, -7.270678e-04, 6.180953e-05),
    4: (-1.149231, -4.572512e-02, 5.230299e-02, -4.233979e-02, 1.40607e-02, 6.569889e-03, -8.385122e-03, 3.49813e-03, -7.031838e-04, 5.676387e-05),
    5: (-3.284993, -5.656326e-03, 1.61268e-02, -3.351617e-02, 5.84641e-02, -6.360551e-02, 4.275037e-02, -1.699065e-02, 3.632925e-03, -3.216349e-04),
    6: (0.0, 2.142045e-02, -1.647028e-02, 3.058059e-02, -2.190456e-02, 3.287302e-03, 6.577392e-03, -4.798226e-03, 1.312491e-03, -1.304009e-04),
    7: (0.0, -5.420061e-03, 2.817144e-02, -5.742781e-02, 7.227364e-02, -5.137278e-02, 1.909878e-02, -2.156538e-03, -6.645505e-04, 1.652672e-04),
    8: (0.0, -4.630409e-02, 2.882554e-03, -1.157563e-02, 1.431416e-02, -9.420585e-03, 1.192411e-03, 2.123425e-03, -1.165998e-03, 1.852683e-04),
    9: (0.0, -4.329455e-02, 1.063228e-02, -8.545529e-03, -6.731477e-03, 1.905496e-02, -1.664952e-02, 7.49433e-03, -1.747217e-03, 1.672191e-04),
    10: (0.0, -7.385332e-02, 4.286024e-02, -1.869196e-02, -1.123076e-03, 6.981774e-03, -4.007486e-03, 1.007891e-03, -1.028962e-04, 1.137319e-06),
    11: (0.0, -7.037175e-02, 4.857793e-02, -2.651648e-02, 4.900806e-03, 3.375119e-03, -2.487764e-03, 6.954482e-04, -9.298546e-05, 4.928072e-06),
    12: (0.0, 3.119863e-02, -3.511791e-04, -1.328055e-02, 8.009462e-03, -2.662044e-03, 5.704342e-04, -8.13314e-05, 6.862196e-06, -2.434849e-07),
    13: (0.0, -2.239582e-03, 1.617978e-02, -9.970577e-03, 2.420547e-03, -2.290297e-04, -1.648673e-05, 6.104999e-06, -5.527009e-07, 1.769115e-08),
    14: (-0.1298987, -2.519423e-02, 1.006183e-02, -6.607845e-03, 2.217346e-03, -4.585924e-04, 5.898871e-05, -4.487312e-06, 1.837032e-07, -3.125685e-09),
    15: (0.0, -3.048836e-03, -2.104169e-03, -1.538836e-03, 7.344968e-04, -1.543752e-04, 1.813698e-05, -1.208818e-06, 4.267634e-08, -6.193604e-10),
    16: (-1.174751, -1.025133e-01, 3.080708e-02, -7.603074e-03, 1.256614e-03, -1.310194e-04, 8.550587e-06, -3.398518e-07, 7.54617e-09, -7.20309e-11),
    17: (-4.689865, -5.146822e-02, 1.290951e-02, -2.664862e-03, 3.707613e-04, -3.272818e-05, 1.818433e-06, -6.21017e-08, 1.195999e-09, -9.902963e-12),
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
