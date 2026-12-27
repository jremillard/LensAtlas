"""US11835688B2/table-1: miniature camera lens, 6 elements, 5.943 mm, f/1.91. RayOptics 0.9.12.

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
EPD = 5.943 / 1.91
HALF_FIELD = 41.14

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.513, None),  # 1: stop
    (2.339, 0.824, (1.5444, 55.82)),
    (9.768, 0.146, None),
    (8.149, 0.455, (1.67, 19.39)),
    (4.093, 0.375, None),  # 5
    (19.4, 0.423, (1.5444, 55.82)),
    (38.592, 0.393, None),
    (12.612, 0.441, (1.5876, 29.04)),
    (8.861, 0.588, None),
    (3.947, 0.809, (1.5346, 55.69)),  # 10
    (-479.226, 0.637, None),
    (8.974, 0.734, (1.5346, 55.69)),
    (2.093, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.653, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.73194, 5.2038e-03, 3.5208e-03, -7.7363e-03, 1.0159e-02, -8.6383e-03, 4.5121e-03, -1.4619e-03, 2.662e-04, -2.1737e-05),
    3: (-30.406, -2.5413e-02, 1.0519e-02, 2.6358e-03, -1.1274e-02, 1.185e-02, -7.4927e-03, 2.8814e-03, -6.2305e-04, 5.7755e-05),
    4: (17.963, -4.0616e-02, 1.8924e-02, 1.2871e-02, -3.3369e-02, 3.701e-02, -2.5441e-02, 1.0965e-02, -2.7061e-03, 2.9162e-04),
    5: (0.3627, -1.6219e-02, 1.5569e-02, 1.1105e-02, -3.7781e-02, 6.7999e-02, -7.5278e-02, 4.9542e-02, -1.7682e-02, 2.6562e-03),
    6: (-53.862, -3.5876e-02, 3.1454e-02, -9.2857e-02, 1.7051e-01, -2.0644e-01, 1.5666e-01, -7.0198e-02, 1.6268e-02, -1.3552e-03),
    7: (58.05, -4.1839e-02, 3.7651e-03, 3.9753e-02, -1.076e-01, 1.3542e-01, -9.9656e-02, 4.3457e-02, -1.0429e-02, 1.0671e-03),
    8: (-59.373, -7.6349e-02, 3.7061e-03, 4.5664e-02, -6.6363e-02, 5.0403e-02, -2.3182e-02, 6.4926e-03, -1.0208e-03, 6.8707e-05),
    9: (13.398, -9.2011e-02, 1.9172e-02, 3.184e-03, -5.6308e-03, 2.2667e-03, -2.2783e-04, -6.6033e-05, 1.7613e-05, -1.1808e-06),
    10: (0.093495, -1.0886e-02, -9.3205e-03, 4.7686e-03, -1.6569e-03, 3.3583e-04, -3.8799e-05, 2.5498e-06, -8.9228e-08, 1.2939e-09),
    11: (55.528, 1.387e-02, -7.8226e-03, 2.5775e-03, -7.1655e-04, 1.3412e-04, -1.5441e-05, 1.05e-06, -3.8721e-08, 5.973e-10),
    12: (-12.06, -9.9774e-02, 2.1112e-02, -1.3973e-03, -1.2803e-04, 3.2316e-05, -2.7994e-06, 1.2904e-07, -3.1615e-09, 3.2529e-11),
    13: (-6.8557, -4.1543e-02, 8.5646e-03, -1.2409e-03, 1.2879e-04, -9.5216e-06, 4.7052e-07, -1.398e-08, 2.1188e-10, -1.1099e-12),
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
