"""US11249286B2/embodiment-1: miniature camera lens, 6 elements, 3.435 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 3.435 / 2.8
HALF_FIELD = 42.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.474, 0.478, (1.5439, 55.95)),
    (9.305, 0.107, None),
    (-50.468, 0.352, (1.5439, 55.95)),
    (-7.267, 0.22, None),  # 5
    (-2.096, 0.345, (1.5672, 37.49)),
    (-1.013, 0.075, None),
    (-1.355, 0.323, (1.6713, 19.24)),
    (15.111, 0.138, None),
    (5.838, 0.696, (1.6713, 19.24)),  # 10
    (-3.143, 0.174, None),
    (9.92, 0.567, (1.5843, 28.25)),
    (1.329, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.337, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.76185, -6.2548e-02, 1.2611e-01, -1.1505e+00, 1.997e+00, -4.5942e-01, 6.2028e-01, -3.1551e+00, 0.0, 0.0),
    3: (0.0, -1.23e-01, 6.8514e-02, -1.65e+00, 3.5119e+00, 7.9496e-02, 1.2094e+00, 7.3228e-04, 0.0, 0.0),
    4: (0.0, -1.1394e-01, 2.3469e-02, -1.75e+00, 3.6946e+00, 1.4867e+00, -5.6133e-01, 1.6763e-03, 0.0, 0.0),
    5: (0.0, -5.887e-02, -2.2607e-01, 3.2176e-01, -1.027e+00, -7.1316e-01, 2.8682e-01, 3.8316e+00, 0.0, 0.0),
    6: (1.3117, -1.3231e-01, 1.1934e-01, -2.3485e-01, -2.4178e-02, -7.7552e-01, -1.6149e+00, -1.0726e+00, 0.0, 0.0),
    7: (-3.5007, -1.4132e-01, -8.2482e-03, 3.0114e-02, 4.6384e-02, -2.7887e-01, -2.3302e-01, 2.1151e-01, 0.0, 0.0),
    8: (-5.6061, -1.3648e-01, 6.7065e-02, -9.9846e-01, 1.6734e+00, -2.4847e+00, 2.3428e+00, -6.2983e-01, 0.0, 0.0),
    9: (0.0, -1.3213e-01, 3.9417e-03, -4.6518e-01, 1.0282e+00, -1.2482e+00, 7.7052e-01, -1.6708e-01, 0.0, 0.0),
    10: (0.0, 4.379e-02, -3.1976e-01, 2.8421e-01, -1.3369e-01, -4.371e-02, 4.723e-02, -5.112e-03, 0.0, 0.0),
    11: (-5.4696, 2.0352e-01, -4.1875e-01, 3.9926e-01, -2.0662e-01, 5.9414e-02, -8.8823e-03, 5.3465e-04, 0.0, 0.0),
    12: (13.088, -1.3541e-01, -2.3816e-01, 3.4815e-01, -1.8977e-01, 5.2215e-02, -6.4947e-03, -6.24e-05, 1.0056e-04, -7.452e-06),
    13: (-2.8868, -2.4381e-01, 1.672e-01, -8.3961e-02, 3.0831e-02, -8.019e-03, 1.3504e-03, -1.2958e-04, 5.4248e-06, -1.3909e-08),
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
