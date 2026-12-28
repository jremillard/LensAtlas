"""US10466446B2/embodiment-2: miniature camera lens, 6 elements, 4.039 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.039 / 2.2
HALF_FIELD = 44.175

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.16, None),  # 1: stop
    (2.054, 0.412, (1.5449, 55.93)),
    (7.024, 0.04, None),
    (3.487, 0.221, (1.6713, 19.24)),
    (3.092, 0.329, None),  # 5
    (-4.433, 0.223, (1.6713, 19.24)),
    (-13.849, 0.113, None),
    (9.088, 0.4, (1.713, 53.87)),
    (-27.613, 0.781, None),
    (26.572, 0.741, (1.5352, 56.09)),  # 10
    (-1.673, 0.692, None),
    (-1.772, 0.3, (1.5352, 56.09)),
    (4.139, 0.249, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.25517, 3.4877e-03, -4.3937e-04, -1.7585e-02, 1.6391e-02, 2.2496e-03, -9.6723e-03, 2.7089e-03),
    3: (-96.801, -7.0791e-03, -9.6623e-03, 1.8783e-02, 9.0764e-03, -1.4087e-03, -1.2892e-02, 4.3936e-03),
    4: (-10.864, -3.4277e-02, -5.7779e-03, 3.1824e-02, 1.6404e-02, -6.8337e-03, -9.8039e-03, 1.216e-03),
    5: (0.14758, -4.6549e-02, -3.2133e-02, 1.0791e-02, 1.3104e-02, -6.2455e-04, -5.5032e-03, 1.4399e-03),
    6: (13.782, 1.1029e-03, -5.3422e-03, -3.5254e-03, 2.1903e-03, -2.8729e-03, -3.6297e-04, 1.1071e-02),
    7: (78.327, -2.7705e-02, 5.7316e-02, 1.1517e-02, -1.4369e-02, 4.1084e-03, -4.1403e-03, 2.4027e-03),
    8: (0.55895, -1.0071e-01, 3.865e-02, 1.5312e-03, -6.5031e-04, 2.3472e-05, -3.5705e-04, -6.5271e-05),
    9: (68.222, -6.6188e-02, 4.5664e-03, -5.7238e-03, 4.2632e-03, -1.3223e-05, -2.1961e-04, 1.2892e-04),
    10: (5.5077, -3.5705e-02, 1.1888e-02, -3.1735e-03, -6.0866e-05, 4.9143e-05, 2.6714e-05, -4.278e-06),
    11: (-0.62778, 2.7688e-02, 5.9196e-03, -6.5135e-04, 2.4229e-04, -3.5789e-05, -6.2576e-06, 1.0894e-06),
    12: (-3.515, -2.2866e-02, 5.7959e-03, 1.3271e-04, -6.7296e-05, -5.7046e-06, 1.5452e-06, -7.4818e-08),
    13: (0.41494, -3.4605e-02, 3.1382e-03, -1.6027e-04, 9.4204e-06, -5.8476e-06, 8.3031e-07, -3.4333e-08),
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
