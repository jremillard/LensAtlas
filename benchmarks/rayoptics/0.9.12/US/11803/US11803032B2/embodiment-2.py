"""US11803032B2/embodiment-2: miniature camera lens, 5 elements, 3.265 mm, f/2.5. RayOptics 0.9.12.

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
EPD = 3.265 / 2.5
HALF_FIELD = 41.075

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.055, None),  # 1: stop
    (2.045, 1.1, (1.5444, 55.82)),
    (39.265, 0.156, None),
    (3.034, 0.22, (1.67, 19.39)),
    (2.838, 0.321, None),  # 5
    (-1.432, 0.299, (1.67, 19.39)),
    (-2.858, 0.03, None),
    (1.796, 0.525, (1.5444, 55.82)),
    (-2.707, 0.397, None),
    (8.158, 0.358, (1.5346, 55.69)),  # 10
    (1.112, 0.364, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.401, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-12.822, 1.1216e-01, 5.2026e-01, -8.3082e+00, 6.3407e+01, -3.0465e+02, 9.3086e+02, -1.7474e+03, 1.8335e+03, -8.2214e+02),
    3: (499.0, -4.5534e-01, 2.3662e+00, -1.975e+01, 1.101e+02, -3.9776e+02, 9.2864e+02, -1.3477e+03, 1.1038e+03, -3.8956e+02),
    4: (-99.069, -1.9533e-01, 2.1093e-01, -6.852e+00, 3.6444e+01, -1.0076e+02, 1.7622e+02, -1.9441e+02, 1.2255e+02, -3.3418e+01),
    5: (-74.745, 1.4916e-01, -2.7135e-01, -2.1695e+00, 9.7269e+00, -1.6647e+01, 1.2915e+01, -1.3661e+00, -4.3023e+00, 2.0166e+00),
    6: (-16.004, 5.1317e-02, 9.5174e-01, -2.9813e+00, 3.5324e+00, -1.7184e+00, 1.5829e+00, -3.9016e+00, 3.7629e+00, -1.2219e+00),
    7: (-13.084, -1.0604e-02, 2.0503e-02, 2.0239e+00, -8.1448e+00, 1.4176e+01, -1.3513e+01, 7.3736e+00, -2.1736e+00, 2.6923e-01),
    8: (-21.519, -3.843e-02, -2.8238e-01, 1.6106e+00, -3.3728e+00, 3.9204e+00, -2.755e+00, 1.1582e+00, -2.6756e-01, 2.6069e-02),
    9: (-0.19811, 9.1695e-02, -4.2843e-01, 7.9725e-01, -3.8876e-01, -1.6431e-01, 2.4867e-01, -1.0649e-01, 2.0749e-02, -1.57e-03),
    10: (-100.0, -3.5293e-01, -4.3045e-02, 4.0266e-01, -3.288e-01, 1.3003e-01, -2.8952e-02, 3.6494e-03, -2.3674e-04, 5.7742e-06),
    11: (-4.7599, -2.6799e-01, 2.2021e-01, -1.317e-01, 6.0478e-02, -2.0306e-02, 4.5878e-03, -6.4776e-04, 5.1332e-05, -1.7387e-06),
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
