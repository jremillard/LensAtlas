"""US11796768B2/embodiment-1: wide-angle lens, 5 elements, 1.872 mm, f/2.22. RayOptics 0.9.12.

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
EPD = 1.872 / 2.22
HALF_FIELD = 59.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.811, None),  # 1: stop
    (6.782, 0.486, (1.5661, 37.71)),
    (1.376, 0.332, None),
    (2.53, 0.81, (1.5444, 55.82)),
    (-3.483, 0.077, None),  # 5
    (1.683, 0.23, (1.6153, 25.94)),
    (2.448, 0.065, None),
    (-14.707, 1.053, (1.5444, 55.82)),
    (-0.907, 0.03, None),
    (2.199, 0.539, (1.67, 19.39)),  # 10
    (0.786, 0.574, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.316, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-197.85, 3.6274e-01, -5.9038e-01, 1.9759e+00, -5.4146e+00, 1.0102e+01, -1.2087e+01, 8.8626e+00, -3.6102e+00, 6.2039e-01),
    3: (-67.795, 2.9791e+00, -1.5938e+01, 7.2221e+01, -1.0009e+02, -4.1326e+02, 1.6244e+03, -3.2507e+02, -4.3221e+03, 3.2521e+03),
    4: (-132.76, 5.8257e-01, 7.0531e+00, -1.8278e+02, 1.7428e+03, -7.2817e+03, 9.5744e+02, 1.0536e+05, -3.5784e+05, 3.8354e+05),
    5: (-0.46014, -1.045e+00, -2.2668e-01, 1.8991e+01, -1.2413e+02, 4.4833e+02, -1.04e+03, 1.5828e+03, -1.4523e+03, 6.0103e+02),
    6: (-14.304, -8.2657e-01, 4.4575e-01, 3.8736e-01, -6.3198e+00, 2.1341e+01, -3.5327e+01, 2.0406e+01, 2.3301e+01, -3.1107e+01),
    7: (0.51026, -6.6413e-02, -1.8169e+00, 6.1322e+00, -1.2792e+01, 1.9135e+01, -1.9527e+01, 1.2636e+01, -4.6301e+00, 7.171e-01),
    8: (140.63, 3.3727e-01, -1.3719e+00, 3.0072e+00, -3.9183e+00, 3.5722e+00, -2.3464e+00, 9.2463e-01, -9.4761e-02, -4.0501e-02),
    9: (-0.64905, 2.4039e-01, -5.6956e-01, 9.5475e-01, -7.2389e-01, 5.6851e-02, 2.8526e-01, -1.751e-01, 4.6632e-02, -7.2879e-03),
    10: (-22.574, -1.1825e-01, -9.0722e-01, 1.7775e+00, -1.7472e+00, 9.6613e-01, -3.6213e-01, 1.0747e-01, -1.3418e-02, -1.771e-03),
    11: (-2.7504, -4.3558e-01, 4.2701e-01, -2.8828e-01, 1.3307e-01, -4.1861e-02, 8.5758e-03, -1.0393e-03, 5.9305e-05, -5.2744e-07),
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
