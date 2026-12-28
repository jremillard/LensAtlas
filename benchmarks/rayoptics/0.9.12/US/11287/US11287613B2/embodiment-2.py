"""US11287613B2/embodiment-2: miniature camera lens, 6 elements, 4.49 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 4.49 / 2.4
HALF_FIELD = 35.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.18, None),  # 1: stop
    (1.838, 0.482, (1.5439, 55.95)),
    (1.897, 0.074, None),
    (1.645, 0.599, (1.5439, 55.95)),
    (3.858, 0.27, None),  # 5
    (25.489, 0.494, (1.5439, 55.95)),
    (-3.29, 0.185, None),
    (-1.988, 0.483, (1.6713, 19.24)),
    (-4.363, 0.138, None),
    (-12.086, 1.024, (1.6713, 19.24)),  # 10
    (-4.18, 0.256, None),
    (8.508, 0.72, (1.6397, 23.53)),
    (1.701, 0.3, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.415, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.803, -5.3824e-02, -2.2263e-02, -6.2159e-03, -3.2931e-02, -1.2096e-02, 5.2379e-02, -4.413e-02, 0.0, 0.0),
    3: (0.0, -1.8373e-01, 6.7659e-02, -9.0475e-02, 4.5231e-02, -1.9093e-02, 9.6024e-04, -5.7788e-05, 0.0, 0.0),
    4: (0.0, -1.7204e-01, 4.3839e-02, -8.2081e-02, 6.6762e-02, -4.0669e-02, -1.261e-11, 2.9054e-11, 0.0, 0.0),
    5: (0.0, -3.9625e-02, 1.8794e-02, -1.2526e-01, 2.6839e-01, -1.6972e-01, 2.3642e-11, -4.6372e-12, 0.0, 0.0),
    6: (0.0, -9.1003e-02, 3.2024e-02, -5.8746e-02, 1.3755e-01, 5.0976e-02, -1.1538e-01, -3.3728e-12, 0.0, 0.0),
    7: (3.5281, -9.5974e-02, -2.0388e-01, 7.8684e-01, -1.2664e+00, 1.0798e+00, -3.8858e-01, -2.1303e-11, 0.0, 0.0),
    8: (1.7127, 2.7993e-02, -4.6917e-01, 1.3468e+00, -1.8562e+00, 1.2267e+00, -3.3027e-01, 2.3015e-11, 0.0, 0.0),
    9: (0.0, 1.9179e-01, -6.8001e-01, 9.8345e-01, -7.4702e-01, 2.264e-01, 1.365e-02, -1.4634e-02, 0.0, 0.0),
    10: (0.0, 1.6329e-01, -4.9199e-01, 4.0063e-01, 1.3162e-01, -8.0431e-01, 1.0856e+00, -8.0951e-01, 3.2791e-01, -5.5466e-02),
    11: (0.78191, -9.2692e-03, 2.4695e-02, -1.4974e-01, 1.9981e-01, -1.4776e-01, 6.8882e-02, -1.9644e-02, 3.083e-03, -2.0254e-04),
    12: (6.5801, -2.1413e-01, 7.4104e-02, -5.6677e-03, -4.8128e-02, 5.3913e-02, -2.5701e-02, 6.2987e-03, -7.8251e-04, 3.9167e-05),
    13: (-1.4289, -2.2006e-01, 1.373e-01, -6.642e-02, 2.302e-02, -5.5137e-03, 8.8743e-04, -9.138e-05, 5.4176e-06, -1.4001e-07),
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
