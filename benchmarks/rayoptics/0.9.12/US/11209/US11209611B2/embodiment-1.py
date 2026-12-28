"""US11209611B2/embodiment-1: miniature camera lens, 6 elements, 3.727 mm, f/2.03. RayOptics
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
EPD = 3.727 / 2.03
HALF_FIELD = 40.855

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.045, None),  # 1: stop
    (2.364, 0.254, (1.6713, 19.24)),
    (3.072, 0.033, None),
    (3.479, 0.64, (1.5449, 55.93)),
    (-3.709, 0.03, None),  # 5
    (4.441, 0.315, (1.6713, 19.24)),
    (1.964, 0.482, None),
    (-3.591, 0.317, (1.651, 21.51)),
    (-8.872, 0.157, None),
    (-11.142, 0.557, (1.5449, 55.93)),  # 10
    (-1.205, 0.591, None),
    (-11.483, 0.342, (1.5449, 55.93)),
    (1.609, 0.754, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.7845, -5.9778e-02, -1.4968e-01, 2.1117e-01, -6.9214e-02, -5.7631e-01, 9.1222e-01, -4.0878e-01),
    3: (0.579, -8.8263e-02, -4.487e-02, 2.3874e-03, -2.3446e-02, 1.7628e-02, 3.7807e-02, -3.4845e-02),
    4: (5.8839, 1.8581e-02, 5.915e-02, -6.2679e-02, 3.9343e-02, 1.3925e-02, -2.9391e-02, 1.021e-02),
    5: (1.2066, 8.3216e-03, -2.3559e-02, 3.8779e-02, 9.7102e-03, 7.7071e-04, -1.508e-02, 1.0647e-02),
    6: (0.0, -1.0772e-01, -4.2994e-02, 1.0471e-02, 1.8769e-02, 5.8492e-03, -1.9214e-02, 1.2523e-02),
    7: (-5.246, 4.9374e-03, -3.7826e-02, 2.4473e-02, 1.2736e-02, -7.9028e-03, -1.1559e-02, 7.5471e-03),
    8: (-2.7808, -1.2022e-01, 5.6867e-02, 1.9997e-03, -5.8567e-03, 7.1402e-03, 1.9242e-02, -1.5263e-02),
    9: (0.0, -1.9953e-01, 2.1603e-02, 1.3353e-02, 1.0355e-04, 3.7812e-04, 1.796e-03, 1.4607e-03),
    10: (33.634, -1.0309e-01, -3.6067e-02, 2.8237e-02, 2.6773e-03, -4.2425e-03, -1.4493e-03, 7.2644e-04),
    11: (-3.1496, -4.2259e-02, 2.2145e-02, -1.9663e-03, -2.0295e-03, 4.525e-04, 3.5686e-04, -1.2055e-04),
    12: (0.0, -3.6556e-02, 8.3083e-03, -6.5638e-04, 3.0674e-05, -1.4048e-06, -1.1417e-07, 1.5284e-08),
    13: (-7.9388, -3.5196e-02, 5.7541e-03, -7.4353e-04, 3.507e-05, -4.3467e-07, -8.2759e-08, 1.2177e-08),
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
