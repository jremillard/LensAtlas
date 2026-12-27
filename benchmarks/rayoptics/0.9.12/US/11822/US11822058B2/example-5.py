"""US11822058B2/example-5: wide-angle lens, 6 elements, 1.46 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.46 / 2.44
HALF_FIELD = 79.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-16.2094, 0.2647, (1.544, 55.93)),  # 1
    (0.8479, 0.4834, None),
    (5.6089, 0.2915, (1.671, 19.24)),
    (9.279, 0.0469, None),
    (0.0, -0.0206, None),  # 5: stop
    (6.454, 0.3563, (1.535, 55.69)),
    (-1.2793, 0.02, None),
    (1.5913, 0.5481, (1.544, 55.93)),
    (-1.5308, 0.1486, None),
    (-1.3089, 0.2972, (1.661, 20.37)),  # 10
    (-72.5927, 0.2279, None),
    (1.8134, 0.6218, (1.535, 55.69)),
    (1.8634, 0.2, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.5606, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 7.25087e-02, -7.122783e-02, 5.005995e-02, -1.29957e-02, -5.339317e-03, 3.718185e-03, -4.647935e-04),
    2: (0.0, 7.651629e-02, 1.595511e+00, -6.680129e+00, 1.155166e+01, 1.92304e+01, -5.888235e+01, -6.434718e+00),
    3: (0.0, -6.612928e-01, -1.62722e+00, 5.070337e+00, -1.358769e+01, -1.169272e+01, 9.236754e+01, -4.671374e+01),
    4: (0.0, -5.352598e-01, 1.042522e-01, -3.659246e-01, 8.19784e+00, -5.305959e+01, 1.262471e+02, -7.856955e+01),
    6: (0.0, 2.878082e-01, 1.090486e+00, -6.343059e-01, -2.595325e+00, 8.389142e+00, -2.87451e+00, -1.467555e+01),
    7: (0.0, 2.386193e-01, -1.300518e-02, 2.915734e+00, -2.299288e+00, 8.146113e-01, -5.492294e-01, 1.060435e+01),
    8: (0.0, -3.580386e-02, 7.586707e-01, -7.995917e+00, 4.647463e+01, -1.384336e+02, 2.064766e+02, -1.26e+02),
    9: (0.0, -3.43599e-03, -4.293507e-01, 2.468508e+00, -9.1877e-01, -9.827602e+00, 2.164491e+01, -1.518947e+01),
    10: (0.0, 2.726412e-01, 4.105693e-01, -8.167526e+00, 4.117646e+01, -1.041626e+02, 1.267483e+02, -5.759182e+01),
    11: (0.0, 3.206008e-01, 3.953662e-01, -2.026529e+00, 5.108369e+00, -9.065113e+00, 8.939331e+00, -3.511051e+00),
    12: (0.0, -4.907161e-01, 9.052728e-01, -1.804219e+00, 2.562662e+00, -2.190852e+00, 9.862871e-01, -1.807467e-01),
    13: (0.0, -3.546533e-01, 3.220927e-01, -3.191399e-01, 1.924989e-01, -5.735314e-02, 2.857176e-03, 1.27346e-03),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
