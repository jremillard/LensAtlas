"""US10598900B2/embodiment-2: miniature camera lens, 6 elements, 4.068 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.068 / 2.2
HALF_FIELD = 43.635

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (2.591, 0.34, (1.618, 63.4)),
    (8.533, 0.035, None),
    (2.066, 0.23, (1.6713, 19.24)),
    (1.716, 0.408, None),  # 5
    (-35.733, 0.23, (1.6713, 19.24)),
    (9.505, 0.05, None),
    (6.828, 0.67, (1.5352, 56.09)),
    (-5.756, 0.73, None),
    (11.939, 0.558, (1.5352, 56.09)),  # 10
    (-2.435, 0.848, None),
    (-1.715, 0.3, (1.5352, 56.09)),
    (6.716, 0.142, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.57141, 2.6047e-02, -6.3275e-03, 2.4015e-02, 8.5037e-03, -1.3198e-02, 1.2815e-02, 0.0),
    3: (-150.0, 4.8135e-02, -5.037e-03, 4.6054e-02, 1.6747e-02, -2.9394e-02, -3.4965e-02, 5.1275e-02),
    4: (-0.3967, -8.3861e-02, 2.8341e-02, 3.0493e-02, -3.1881e-02, -1.1819e-02, 5.1764e-03, 8.3398e-04),
    5: (0.0, -1.0038e-01, 5.4801e-03, 1.446e-02, -1.1619e-02, -1.125e-02, -3.758e-03, 1.8606e-03),
    6: (0.0, -4.8863e-02, -1.608e-02, -1.0849e-02, -1.0935e-03, -2.1262e-03, 1.2708e-04, 3.4264e-03),
    7: (51.943, -7.0698e-02, 1.8325e-02, 6.942e-03, -1.3504e-02, 5.6362e-03, -4.4551e-04, 0.0),
    8: (-0.682, -7.8687e-02, 4.1878e-02, -3.4432e-03, -9.5487e-04, 5.0389e-04, -3.322e-04, 1.7177e-04),
    9: (0.18953, -6.1646e-02, -5.1858e-03, -2.2763e-04, 1.9608e-03, -1.2897e-03, 7.2624e-05, 4.1712e-04),
    10: (36.041, -3.1342e-02, 5.8274e-03, -3.7344e-03, 1.4976e-04, 2.8807e-06, 7.2883e-06, -1.4559e-06),
    11: (-0.43125, 2.4762e-02, 6.8294e-03, -2.0831e-03, 2.2964e-04, -5.4968e-06, -5.0152e-07, -1.4456e-08),
    12: (-3.1281, -3.237e-02, 7.23e-03, 1.01e-04, -6.9338e-05, -6.082e-06, 1.3722e-06, -5.0892e-08),
    13: (3.4157, -2.834e-02, 3.0246e-03, -2.3376e-04, 5.8529e-06, -4.747e-06, 8.1636e-07, -4.0595e-08),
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
