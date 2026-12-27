"""US12000986B2/embodiment-3: miniature camera lens, 5 elements, 3.87 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 3.87 / 1.9
HALF_FIELD = 39.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.413, None),  # 1: stop
    (1.447, 0.639, (1.5444, 55.82)),
    (8.212, 0.1, None),
    (-13.112, 0.22, (1.67, 19.39)),
    (6.605, 0.324, None),  # 5
    (4.877, 0.23, (1.661, 20.53)),
    (5.621, 0.469, None),
    (-4.413, 0.586, (1.5444, 55.82)),
    (-1.862, 0.437, None),
    (2.095, 0.492, (1.5346, 55.69)),  # 10
    (0.998, 0.4, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.513, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.0922, 3.7068e-02, 8.1258e-02, -1.523e-01, 7.2339e-02, 3.6754e-01, -7.1431e-01, 4.7054e-01, -5.4207e-02, -3.9735e-02),
    3: (13.251, -1.2441e-02, -1.6005e-01, 1.708e+00, -8.1512e+00, 2.2667e+01, -3.8231e+01, 3.8459e+01, -2.1243e+01, 4.9516e+00),
    4: (10.0, 3.3014e-02, -6.9352e-02, 1.3565e+00, -6.9514e+00, 2.002e+01, -3.4843e+01, 3.6212e+01, -2.0679e+01, 4.987e+00),
    5: (26.15, 3.8343e-02, 2.505e-01, -2.0398e+00, 1.219e+01, -4.2041e+01, 8.6133e+01, -1.0357e+02, 6.7611e+01, -1.8459e+01),
    6: (9.6022, -1.7494e-01, 9.6628e-02, -1.1072e+00, 5.3449e+00, -1.6421e+01, 3.1387e+01, -3.6354e+01, 2.332e+01, -6.3064e+00),
    7: (-3.8957, -1.1643e-01, 8.3915e-03, -2.9559e-01, 1.1972e+00, -3.0962e+00, 4.9267e+00, -4.6864e+00, 2.4539e+00, -5.3548e-01),
    8: (-2.4515, -3.3063e-02, -4.9822e-02, 6.3206e-02, 7.0746e-02, -1.9355e-01, 1.5367e-01, -5.7497e-02, 1.0387e-02, -7.2942e-04),
    9: (-0.59997, -1.7249e-01, 3.0628e-01, -4.2515e-01, 4.4709e-01, -2.7867e-01, 1.0122e-01, -2.123e-02, 2.3797e-03, -1.0982e-04),
    10: (-10.0, -5.1527e-01, 4.4701e-01, -2.3964e-01, 8.8897e-02, -2.2859e-02, 3.9714e-03, -4.4332e-04, 2.8667e-05, -8.1598e-07),
    11: (-5.1559, -2.1657e-01, 1.6221e-01, -8.4803e-02, 3.0943e-02, -7.8597e-03, 1.3447e-03, -1.4671e-04, 9.1687e-06, -2.482e-07),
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
