"""US11543624B2/embodiment-3: miniature camera lens, 6 elements, 3.372 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 3.372 / 2.4
HALF_FIELD = 43.725

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.085, None),  # 1: stop
    (2.81, 0.292, (1.5445, 55.99)),
    (5.609, 0.14, None),
    (-823.719, 0.263, (1.5445, 55.99)),
    (569.479, 0.132, None),  # 5
    (-7.579, 0.736, (1.6613, 20.37)),
    (36.761, 0.074, None),
    (-12.35, 0.627, (1.5352, 56.09)),
    (-1.799, 0.518, None),
    (-0.853, 0.214, (1.6713, 19.24)),  # 10
    (-1.028, 0.03, None),
    (1.126, 0.786, (1.5352, 56.09)),
    (1.104, 1.657, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (13.272, 6.3451e-02, -1.9249e-01, 1.2446e+00, -2.2274e+00, -7.8504e+00, 3.188e+01, -3.2442e+01, 0.0, 0.0),
    3: (65.44, 1.837e-01, 1.7854e-01, -8.3349e-01, 1.1547e+00, 1.2366e+00, 2.4201e+00, -1.7745e+01, 0.0, 0.0),
    4: (100.91, 4.9047e-02, -1.1803e-01, 7.8119e-02, -1.3723e-01, -2.3062e-01, 2.3927e+00, -7.514e+00, 0.0, 0.0),
    5: (-93.325, -1.4788e-01, -1.8576e-01, -1.2337e-01, 1.7798e-01, -6.0818e-02, 6.2676e-02, -1.2761e+00, 0.0, 0.0),
    6: (105.37, -1.6475e-01, -2.2005e-01, -1.0336e-01, 9.8662e-02, -1.4431e-01, -3.3565e-01, 2.8609e-01, -1.1606e+00, 1.763e+00),
    7: (-18517.0, -4.8903e-02, -6.7575e-02, -2.3347e-02, 1.6752e-02, 2.2093e-03, -4.4365e-02, 3.383e-02, -1.991e-04, -7.2713e-04),
    8: (-249.43, -8.952e-02, 2.6591e-02, 1.1461e-03, -4.5565e-02, -2.463e-02, 8.7607e-02, -1.486e-02, -2.986e-03, -4.8597e-03),
    9: (1.0527, -1.4255e-01, 6.0024e-02, 1.5883e-02, -2.9544e-03, 4.7137e-03, 4.0332e-03, 4.7507e-04, 1.3372e-03, 1.6703e-03),
    10: (-4.6712, 5.6031e-03, -9.51e-03, 1.1192e-02, 8.1371e-04, -4.3136e-03, -1.67e-03, 1.8391e-03, -1.0874e-05, -7.9681e-05),
    11: (-4.67, 6.0951e-02, -1.0139e-02, -7.4394e-04, 4.115e-04, 2.254e-04, 5.4994e-05, -2.1245e-05, 3.0718e-06, -1.5314e-06),
    12: (-2.989, -4.6336e-02, 6.5188e-03, 1.1392e-04, -2.0799e-05, -4.0433e-06, -2.4643e-06, 4.6501e-07, 8.6676e-09, -3.8256e-09),
    13: (-2.8376, -4.0689e-02, 8.554e-03, -9.9316e-04, 5.7577e-05, 3.9887e-07, -2.6063e-08, -2.5911e-08, -3.7311e-10, 1.3075e-10),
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
