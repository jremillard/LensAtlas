"""US11624894B2/table-9: miniature camera lens, 7 elements, 4.328 mm, f/1.48. RayOptics 0.9.12.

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
EPD = 4.328 / 1.48
HALF_FIELD = 38.755

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.69, None),  # 1: stop
    (1.809, 0.967, (1.5267, 76.7)),
    (4.277, 0.134, None),
    (3.354, 0.25, (1.6713, 19.24)),
    (3.061, 0.335, None),  # 5
    (8.615, 0.253, (1.5444, 55.95)),
    (17.488, 0.127, None),
    (-11.983, 0.363, (1.5444, 55.95)),
    (-16.763, 0.234, None),
    (3.745, 0.305, (1.6153, 25.96)),  # 10
    (2.632, 0.152, None),
    (2.861, 0.561, (1.5444, 55.95)),
    (-6.146, 0.33, None),
    (-25.683, 0.347, (1.5352, 56.11)),
    (1.766, 0.309, None),  # 15
    (0.0, 0.3, (1.5168, 64.17)),
    (0.0, 0.313, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.14546, -4.5095e-03, 2.7214e-02, -6.6817e-02, 1.026e-01, -9.843e-02, 5.9294e-02, -2.1844e-02, 4.5017e-03, -4.0674e-04),
    3: (3.0117, -5.8463e-02, 1.7947e-02, -2.6093e-02, 6.2735e-02, -9.2732e-02, 8.1483e-02, -4.3013e-02, 1.2566e-02, -1.559e-03),
    4: (4.2607, -1.1069e-01, 4.6017e-02, -1.592e-01, 4.5952e-01, -6.9684e-01, 6.3128e-01, -3.4615e-01, 1.0632e-01, -1.4027e-02),
    5: (-1.4843, -3.5567e-02, -4.3543e-02, 2.899e-01, -8.8529e-01, 1.8751e+00, -2.4809e+00, 1.9655e+00, -8.5487e-01, 1.5794e-01),
    6: (-1.3209, -3.2739e-03, -7.1864e-02, 1.485e-01, -3.8877e-01, 7.2227e-01, -9.5255e-01, 8.013e-01, -3.8651e-01, 8.1214e-02),
    7: (61.298, 3.2776e-02, -2.1419e-01, 4.6815e-01, -7.4718e-01, 7.5447e-01, -4.7594e-01, 1.7332e-01, -2.9999e-02, 1.5202e-03),
    8: (64.717, 1.0061e-03, -1.4907e-01, 1.6948e-01, -2.4747e-02, -1.9176e-01, 2.812e-01, -1.7461e-01, 5.1199e-02, -5.8144e-03),
    9: (-50.412, -4.8927e-02, -3.6024e-02, -6.9274e-02, 2.1052e-01, -2.6094e-01, 1.9428e-01, -8.4245e-02, 1.9462e-02, -1.8589e-03),
    10: (1.8063, -1.2501e-01, 1.991e-01, -3.5034e-01, 4.1154e-01, -3.4636e-01, 1.9392e-01, -6.672e-02, 1.2484e-02, -9.5472e-04),
    11: (-4.26, -1.4153e-01, 7.2029e-02, 3.4264e-02, -1.0201e-01, 7.9202e-02, -3.2015e-02, 7.2589e-03, -8.6956e-04, 4.2683e-05),
    12: (-21.937, 1.1229e-01, -2.8897e-01, 2.9599e-01, -2.0823e-01, 9.5189e-02, -2.7552e-02, 4.8959e-03, -4.8699e-04, 2.0667e-05),
    13: (-3.9362, 1.7841e-01, -2.1915e-01, 1.2408e-01, -4.8332e-02, 1.3206e-02, -2.349e-03, 2.517e-04, -1.46e-05, 3.506e-07),
    14: (74.71, -1.9845e-01, 5.7796e-02, -1.6104e-03, -8.9451e-04, -2.1387e-04, 1.1781e-04, -1.8359e-05, 1.2967e-06, -3.5875e-08),
    15: (-12.148, -1.0344e-01, 2.2619e-02, 5.4867e-03, -4.8281e-03, 1.382e-03, -2.1831e-04, 2.0059e-05, -9.9386e-07, 2.0281e-08),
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
