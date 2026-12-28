"""US11333858B2/embodiment-1: miniature camera lens, 6 elements, 3.439 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 3.439 / 2.8
HALF_FIELD = 42.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.46, 0.469, (1.5439, 55.95)),
    (4.563, 0.089, None),
    (6.627, 0.339, (1.5439, 55.95)),
    (-28.453, 0.24, None),  # 5
    (-2.485, 0.391, (1.5672, 37.49)),
    (-0.974, 0.066, None),
    (-1.251, 0.28, (1.6713, 19.24)),
    (12.364, 0.149, None),
    (5.917, 0.703, (1.6713, 19.24)),  # 10
    (-3.076, 0.179, None),
    (10.636, 0.591, (1.5843, 28.25)),
    (1.341, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.322, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.81591, -7.6075e-02, 1.8166e-01, -1.2328e+00, 1.8968e+00, -4.5942e-01, 6.2028e-01, -3.1551e+00, 0.0, 0.0),
    3: (0.0, -1.271e-01, -1.8059e-02, -1.4167e+00, 2.5209e+00, 7.9496e-02, 1.2094e+00, 7.3228e-04, 0.0, 0.0),
    4: (0.0, -1.1559e-01, 9.872e-02, -2.0939e+00, 3.4486e+00, 1.4867e+00, -5.6133e-01, 1.6763e-03, 0.0, 0.0),
    5: (0.0, -3.3749e-02, -2.1626e-01, 4.0177e-01, -9.9311e-01, -7.1316e-01, 2.8682e-01, 3.8316e+00, 0.0, 0.0),
    6: (1.3671, -1.3018e-01, 1.0313e-01, -2.3678e-01, 2.0464e-01, -7.7552e-01, -1.6149e+00, -1.0726e+00, 0.0, 0.0),
    7: (-5.1639, -1.3944e-01, -5.5281e-02, 3.7807e-02, 6.9705e-02, -2.7327e-01, -2.7348e-01, 8.1577e-02, 0.0, 0.0),
    8: (-8.6509, -1.4775e-01, 7.8483e-02, -9.8873e-01, 1.6627e+00, -2.509e+00, 2.3006e+00, -6.8781e-01, 0.0, 0.0),
    9: (0.0, -2.1571e-01, 4.0698e-01, -1.3732e+00, 2.2085e+00, -2.1981e+00, 1.2237e+00, -2.6513e-01, 0.0, 0.0),
    10: (0.0, -3.8644e-02, 9.8996e-03, -2.3775e-01, 3.4294e-01, -3.0737e-01, 1.3116e-01, -1.7465e-02, 0.0, 0.0),
    11: (-6.0642, 1.649e-01, -3.2369e-01, 3.1331e-01, -1.6819e-01, 5.0428e-02, -7.8714e-03, 4.9596e-04, 0.0, 0.0),
    12: (14.473, -1.1459e-01, -2.97e-01, 4.2081e-01, -2.4173e-01, 7.5439e-02, -1.3008e-02, 1.0422e-03, -2.4156e-06, -3.42e-06),
    13: (-2.7752, -2.1917e-01, 1.1966e-01, -4.1441e-02, 8.2776e-03, -4.579e-04, -2.6194e-04, 8.1813e-05, -1.004e-05, 4.6635e-07),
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
