"""US11874442B2/table-1: wide-angle lens, 5 elements, 1.908 mm, f/2.22. RayOptics 0.9.12.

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
EPD = 1.908 / 2.22
HALF_FIELD = 61.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.149, None),  # 1: stop
    (-3.386, 0.3, (1.5444, 55.82)),
    (5.466, 0.805, None),
    (2.279, 0.727, (1.5444, 55.82)),
    (-2.096, 0.194, None),  # 5
    (4.811, 0.223, (1.67, 19.39)),
    (2.509, 0.266, None),
    (-45.465, 0.965, (1.5346, 55.69)),
    (-0.915, 0.072, None),
    (2.009, 0.477, (1.661, 20.53)),  # 10
    (0.748, 0.651, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.284, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (3.2774, 6.3247e-01, -1.0216e+00, 1.711e+00, -2.2527e+00, 2.1286e+00, -1.3606e+00, 5.5239e-01, -1.283e-01, 1.2981e-02),
    3: (1.843, 8.882e-01, -2.1726e+00, 1.0743e+01, -4.2422e+01, 1.1633e+02, -2.079e+02, 2.321e+02, -1.4665e+02, 3.9613e+01),
    4: (-30.203, 1.155e-01, 4.0456e+00, -7.704e+01, 7.5495e+02, -4.5835e+03, 1.7541e+04, -4.1223e+04, 5.4326e+04, -3.0747e+04),
    5: (4.4098, -2.5242e-01, 1.1083e+00, -9.0779e+00, 5.022e+01, -1.8134e+02, 4.2125e+02, -6.1496e+02, 5.1382e+02, -1.8715e+02),
    6: (-94.204, -2.3258e-01, -1.9707e+00, 1.5098e+01, -6.5209e+01, 1.7421e+02, -2.8344e+02, 2.6321e+02, -1.2067e+02, 1.8146e+01),
    7: (-5.5668, -1.1906e-01, -1.4224e+00, 9.1695e+00, -3.2177e+01, 7.1783e+01, -1.0167e+02, 8.8137e+01, -4.2569e+01, 8.7725e+00),
    8: (-99.765, 1.9578e-01, -8.0875e-01, 2.3507e+00, -4.4961e+00, 5.5126e+00, -4.288e+00, 2.0538e+00, -5.5487e-01, 6.4924e-02),
    9: (-2.0913, 1.9628e-01, -5.4414e-01, 8.6831e-01, -7.6174e-01, 3.8799e-01, -1.5457e-01, 7.337e-02, -2.7011e-02, 4.0832e-03),
    10: (-3.5261, -2.7184e-01, -4.3735e-02, 4.0069e-01, -5.4834e-01, 4.0929e-01, -1.9593e-01, 5.9529e-02, -1.0175e-02, 7.3074e-04),
    11: (-3.9544, -2.2976e-01, 2.0766e-01, -1.3598e-01, 6.0181e-02, -1.7894e-02, 3.4401e-03, -3.9604e-04, 2.3145e-05, -4.2551e-07),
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
