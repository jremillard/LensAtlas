"""US11513322B2/embodiment-1: wide-angle lens, 8 elements, 7.736 mm, f/1.98. RayOptics 0.9.12.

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
EPD = 7.736 / 1.98
HALF_FIELD = 45.245

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.516, None),  # 1: stop
    (3.316, 0.651, (1.545, 55.81)),
    (3.958, 0.393, None),
    (7.538, 0.239, (1.6701, 19.39)),
    (6.821, 0.053, None),  # 5
    (7.276, 0.779, (1.545, 55.81)),
    (-11.365, 0.152, None),
    (15.404, 0.23, (1.6701, 19.39)),
    (8.865, 0.86, None),
    (45.207, 0.281, (1.67, 19.4)),  # 10
    (26.523, 0.478, None),
    (7.691, 0.634, (1.661, 20.53)),
    (5.705, 0.64, None),
    (3.834, 0.865, (1.545, 55.81)),
    (14.547, 1.78, None),  # 15
    (-4.466, 0.749, (1.545, 55.81)),
    (13.912, 0.319, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.233, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.82835, 4.8909e-04, 1.9998e-04, -1.3294e-03, 1.1924e-03, -6.5641e-04, 2.1456e-04, -4.2241e-05, 4.6552e-06, -2.2371e-07),
    3: (-0.21365, -4.0862e-04, -4.5111e-03, 4.9329e-03, -4.5581e-03, 2.7607e-03, -1.083e-03, 2.5824e-04, -3.276e-05, 1.614e-06),
    4: (11.335, -1.1717e-02, -1.1253e-02, 7.8514e-03, -2.0778e-03, -4.0612e-04, 4.6825e-04, -1.4184e-04, 2.0478e-05, -1.2827e-06),
    5: (-21.007, 1.719e-02, -3.4744e-02, 2.3118e-02, -5.2772e-03, -2.0903e-03, 1.7837e-03, -5.0529e-04, 6.6304e-05, -3.3737e-06),
    6: (10.563, 1.6138e-02, -2.8578e-02, 1.6926e-02, -2.2014e-03, -3.1815e-03, 2.0841e-03, -5.7733e-04, 7.8999e-05, -4.4046e-06),
    7: (-1.8902, -5.0656e-03, -4.3913e-03, 4.7703e-03, -2.6642e-03, 9.7438e-04, -2.5322e-04, 4.762e-05, -5.5924e-06, 2.7473e-07),
    8: (33.404, 1.8953e-03, -6.9057e-03, 6.1949e-03, -2.2545e-03, 1.1723e-04, 2.0152e-04, -7.4301e-05, 1.0933e-05, -6.1118e-07),
    9: (8.498, 4.5908e-03, -5.2777e-03, 3.9646e-03, -1.3507e-03, 7.7523e-05, 9.519e-05, -3.193e-05, 4.0514e-06, -1.8183e-07),
    10: (25.439, 5.2286e-03, -1.3462e-02, 7.3196e-03, -3.2206e-03, 1.2136e-03, -3.6926e-04, 7.695e-05, -9.3092e-06, 4.8687e-07),
    11: (78.507, 7.558e-03, -1.5134e-02, 7.4644e-03, -2.8015e-03, 8.2957e-04, -1.9086e-04, 3.07e-05, -2.9606e-06, 1.2698e-07),
    12: (-87.028, 8.7331e-03, -7.6868e-03, 3.3713e-03, -1.1514e-03, 2.7233e-04, -4.3235e-05, 4.3275e-06, -2.4353e-07, 5.7799e-09),
    13: (-39.453, -7.2721e-03, 4.5573e-04, 1.5371e-04, -1.1813e-04, 3.1536e-05, -4.8252e-06, 4.4063e-07, -2.2104e-08, 4.6412e-10),
    14: (-9.1367, -1.6162e-04, -1.0439e-03, 2.0475e-04, -3.8343e-05, 5.0595e-06, -4.6256e-07, 2.812e-08, -1.0022e-09, 1.5533e-11),
    15: (6.2965, -1.65e-04, -9.5236e-04, 1.4428e-04, -1.6612e-05, 1.4634e-06, -8.6625e-08, 3.1536e-09, -6.3644e-11, 5.4561e-13),
    16: (-0.65339, -8.6459e-03, 6.4262e-04, 2.1574e-05, -2.1218e-06, -5.5401e-08, 1.0122e-08, -4.2375e-10, 8.1433e-12, -6.2545e-14),
    17: (3.6175, -6.4979e-03, 1.9557e-04, 2.0092e-05, -2.5818e-06, 1.3583e-07, -4.2822e-09, 8.4563e-11, -9.6105e-13, 4.7564e-15),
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
