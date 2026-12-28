"""US11333859B2/embodiment-2: miniature camera lens, 6 elements, 3.615 mm, f/1.87. RayOptics
0.9.12.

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
EPD = 3.615 / 1.87
HALF_FIELD = 38.64

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.286, None),  # 1: stop
    (1.665, 0.593, (1.5457, 55.95)),
    (1.64, 0.07, None),
    (1.52, 0.181, (1.6672, 20.41)),
    (1.443, 0.264, None),  # 5
    (3.638, 0.383, (1.5457, 55.95)),
    (3.502, 0.037, None),
    (2.891, 0.395, (1.5456, 56.03)),
    (-53.755, 0.477, None),
    (2.909, 0.519, (1.5457, 55.95)),  # 10
    (-12.934, 0.774, None),
    (7.45, 0.212, (1.5456, 56.03)),
    (1.573, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.321, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.61421, -3.5291e-02, 4.0048e-02, -1.5196e-01, 2.9569e-01, -3.2096e-01, 1.73e-01, -3.4182e-02),
    3: (-15.103, -8.9101e-02, 2.2141e-01, -3.196e-01, 3.9073e-01, -2.2912e-01, -2.3483e-02, 1.0125e-01),
    4: (-4.2101, -4.2649e-01, 5.3402e-01, -2.8026e-01, -1.0876e-02, 5.727e-02, -1.4803e-01, 1.2368e-01),
    5: (-1.09, -2.0788e-01, 3.0359e-01, -4.7683e-01, 1.284e+00, -2.3948e+00, 2.0759e+00, -7.929e-01),
    6: (8.7208, -4.0526e-02, -4.3061e-02, 1.234e-01, -8.3619e-01, 1.5958e+00, -1.3534e+00, 3.7956e-01),
    7: (-59.058, -3.5267e-01, -1.2819e-01, 1.4727e+00, -2.7531e+00, 2.4457e+00, -1.1026e+00, 2.8921e-01),
    8: (2.9339, -6.6182e-01, 4.2736e-01, 1.3402e-01, 4.5316e-01, -1.7926e+00, 1.7116e+00, -5.2392e-01),
    9: (2249.1, -2.6506e-01, 5.6787e-02, 3.0387e-01, -4.1079e-01, 2.0851e-01, -5.1792e-02, -2.7809e-03),
    10: (-34.879, -1.4474e-02, -1.5093e-01, -5.9769e-02, 3.4552e-01, -3.2953e-01, 1.3733e-01, -2.2915e-02),
    11: (-359.23, -6.8635e-02, -1.3982e-02, -8.8883e-02, 1.496e-01, -7.8317e-02, 1.711e-02, -1.2205e-03),
    12: (-3376.8, -3.0062e-01, 1.3095e-01, 2.1038e-03, -1.5105e-02, 4.2516e-03, -4.4576e-04, 1.207e-05),
    13: (-10.56, -1.6046e-01, 1.1953e-01, -5.1514e-02, 1.4225e-02, -2.4703e-03, 2.4475e-04, -1.046e-05),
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
