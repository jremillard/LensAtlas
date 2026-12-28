"""US11262549B2/embodiment-2: miniature camera lens, 7 elements, 5.243 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.243 / 1.9
HALF_FIELD = 37.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.226, None),  # 1: stop
    (2.849, 0.441, (1.5439, 55.95)),
    (5.353, 0.34, None),
    (3.528, 0.731, (1.5439, 55.95)),
    (-4.23, 0.055, None),  # 5
    (-6.017, 0.23, (1.9515, 29.83)),
    (7.197, 0.245, None),
    (8.437, 0.653, (1.615, 25.92)),
    (7.926, 0.129, None),
    (147.167, 1.071, (1.5672, 37.49)),  # 10
    (-11.61, 0.309, None),
    (1.866, 0.885, (1.5672, 37.49)),
    (3.777, 0.548, None),
    (-5.753, 0.39, (1.9515, 29.83)),
    (5.743, 0.118, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.624, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.3151e-02, -5.017e-03, -7.4229e-04, -6.3406e-04, 1.9088e-04, 1.2677e-04, -7.7209e-05),
    3: (0.0, -3.1053e-02, -2.1925e-03, 1.0521e-03, -3.2491e-04, 4.4533e-04, -7.8238e-05, -4.6283e-05),
    4: (0.0, -2.635e-02, -2.4056e-03, 3.1553e-03, 1.7278e-03, -4.988e-04, -9.8411e-05, 3.72e-05),
    5: (0.0, -1.2559e-02, -4.4719e-03, 2.0393e-03, 6.6275e-04, 2.3639e-05, -2.8186e-05, -1.3207e-05),
    6: (0.0, 1.0656e-02, -2.5957e-02, 3.4147e-02, -4.1364e-02, 2.8277e-02, -8.8218e-03, 9.6269e-04),
    7: (0.0, -8.1869e-03, 6.5403e-03, -3.1032e-02, 3.983e-02, -3.1818e-02, 1.4561e-02, -2.5839e-03),
    8: (0.0, -6.4759e-02, 5.2209e-02, -1.0772e-01, 1.2408e-01, -8.555e-02, 3.2057e-02, -4.7665e-03),
    9: (0.0, -3.9304e-02, 4.1064e-02, -4.1281e-02, 2.2076e-02, -5.8391e-03, 7.2259e-04, -3.2747e-05),
    10: (0.0, -3.8807e-02, 7.3322e-02, -6.5953e-02, 3.3428e-02, -9.646e-03, 1.5069e-03, -1.0115e-04),
    11: (0.0, -2.0274e-01, 1.7065e-01, -1.0654e-01, 4.537e-02, -1.2294e-02, 1.8811e-03, -1.2141e-04),
    12: (-8.3431, -6.2548e-02, 3.0108e-03, -6.2028e-04, -1.3579e-03, 5.9537e-04, -7.7364e-05, 2.7563e-06),
    13: (0.0, 1.7338e-02, -2.4089e-02, 8.1224e-03, -1.5092e-03, 1.6152e-04, -9.2956e-06, 2.1974e-07),
    14: (0.0, 2.3834e-02, -4.8057e-03, 1.6985e-03, -4.1163e-04, 5.2469e-05, -3.3425e-06, 8.3414e-08),
    15: (0.0, -2.5472e-02, 2.9819e-03, 1.2637e-05, -4.4637e-05, 4.8235e-06, -2.2238e-07, 3.9319e-09),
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
