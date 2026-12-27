"""US12392994B2/embodiment-3: miniature camera lens, 7 elements, 5.441 mm, f/2. RayOptics 0.9.12.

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
EPD = 5.441 / 2
HALF_FIELD = 39.575

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.201, None),  # 1: stop
    (3.959, 0.625, (1.5444, 55.82)),
    (11.567, 0.078, None),
    (5.109, 0.844, (1.67, 19.39)),
    (3.19, 0.319, None),  # 5
    (5.645, 0.573, (1.5444, 55.82)),
    (-32.46, 0.064, None),
    (-27.683, 0.526, (1.5444, 55.82)),
    (-32.062, 0.369, None),
    (7.49, 0.38, (1.5661, 37.71)),  # 10
    (7.454, 0.471, None),
    (1.891, 0.687, (1.5444, 55.82)),
    (2.592, 1.032, None),
    (14.78, 0.432, (1.5444, 55.82)),
    (2.931, 0.465, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.15527, -5.986e-03, 1.3624e-02, -4.8205e-02, 1.0262e-01, -1.2965e-01, 1.0013e-01, -4.6453e-02, 1.1889e-02, -1.2914e-03),
    3: (-3.1022, -8.2636e-02, 9.2173e-02, -4.2091e-02, -4.4355e-02, 1.0711e-01, -9.9506e-02, 5.0048e-02, -1.3412e-02, 1.507e-03),
    4: (-16.828, -7.064e-02, 9.2355e-02, -1.1339e-01, 1.5685e-01, -1.8015e-01, 1.3581e-01, -6.136e-02, 1.4837e-02, -1.447e-03),
    5: (-2.5121, -2.1675e-02, -5.0406e-03, 4.9233e-02, -1.021e-01, 1.2643e-01, -1.0181e-01, 5.1081e-02, -1.4521e-02, 1.7872e-03),
    6: (13.595, -2.9137e-02, 2.1076e-02, -7.1832e-02, 1.0789e-01, -1.0879e-01, 6.9055e-02, -2.6855e-02, 5.5871e-03, -4.5528e-04),
    7: (29.969, 3.7957e-02, -1.2306e-01, 1.4732e-01, -9.9814e-02, 1.5108e-02, 2.2476e-02, -1.555e-02, 4.0984e-03, -4.0163e-04),
    8: (-12.989, 5.9403e-02, -1.9057e-01, 2.5659e-01, -2.0749e-01, 9.7173e-02, -2.4204e-02, 2.4783e-03, 7.6474e-05, -2.474e-05),
    9: (-27.936, 3.9981e-02, -1.3736e-01, 1.4683e-01, -9.8207e-02, 4.2529e-02, -1.178e-02, 1.9922e-03, -1.8418e-04, 7.0183e-06),
    10: (10.941, 4.5756e-02, -7.8196e-02, 5.5622e-02, -2.4699e-02, 6.5012e-03, -9.2859e-04, 1.0516e-05, 1.7912e-05, -1.8419e-06),
    11: (7.1409, -4.5749e-02, 2.9592e-02, -2.4851e-02, 1.8768e-02, -9.0351e-03, 2.5349e-03, -4.0641e-04, 3.4825e-05, -1.2466e-06),
    12: (-2.9909, -4.8409e-02, 2.145e-02, -1.3523e-02, 5.2835e-03, -1.2983e-03, 1.9962e-04, -1.8258e-05, 9.0019e-07, -1.8348e-08),
    13: (-5.4199, 6.858e-03, -5.3873e-03, 9.6261e-04, -6.4452e-05, -3.6805e-06, 8.8877e-07, -4.9728e-08, 4.9247e-10, 2.5686e-11),
    14: (-30.0, -8.6138e-02, 3.3467e-02, -6.6395e-03, 8.2526e-04, -6.83e-05, 3.7902e-06, -1.3572e-07, 2.8251e-09, -2.5822e-11),
    15: (-6.9909, -5.3989e-02, 1.9177e-02, -4.2792e-03, 6.1671e-04, -5.8375e-05, 3.6064e-06, -1.3936e-07, 3.0398e-09, -2.843e-11),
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
