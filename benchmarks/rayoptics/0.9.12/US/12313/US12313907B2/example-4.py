"""US12313907B2/example-4: miniature camera lens, 6 elements, 5.84 mm, f/2.41. RayOptics 0.9.12.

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
EPD = 5.84 / 2.41
HALF_FIELD = 26.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.6244, None),  # 1: stop
    (1.4904, 0.8992, (1.544, 55.86)),
    (9.3896, 0.1238, None),
    (7.0052, 0.2401, (1.661, 20.37)),
    (2.4219, 0.3338, None),  # 5
    (6.224, 0.279, (1.535, 55.66)),
    (5.6537, 0.4639, None),
    (0.0, 0.2407, (1.661, 20.37)),
    (0.0, 0.7708, None),
    (18.7606, 0.3627, (1.544, 55.86)),  # 10
    (3.8422, 0.2458, None),
    (-33.4749, 0.5882, (1.661, 20.37)),
    (-56.4318, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.4364, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.505984e-03, 3.368351e-04, 1.104571e-02, -1.239587e-02, 5.154436e-03, 0.0, 0.0),
    3: (0.0, -6.747949e-02, 2.031977e-01, -2.406311e-01, 1.60384e-01, -4.615591e-02, 0.0, 0.0),
    4: (0.0, -2.300133e-01, 6.271848e-01, -8.477833e-01, 6.354143e-01, -1.365681e-01, -1.18348e-01, 5.588802e-02),
    5: (0.0, -2.287371e-01, 6.499919e-01, -7.622255e-01, 1.774331e-01, 1.231854e+00, -1.699964e+00, 7.223028e-01),
    6: (0.0, -2.033308e-01, 4.630473e-01, -8.356016e-01, 1.71879e+00, -2.146778e+00, 1.412161e+00, -3.986553e-01),
    7: (0.0, -1.430508e-01, 3.223782e-01, -3.374331e-01, 4.683363e-01, -3.319245e-01, 7.10478e-02, 0.0),
    8: (0.0, -1.702562e-01, -1.686218e-01, 7.358079e-01, -1.210415e+00, 1.115936e+00, -5.242396e-01, 8.999748e-02),
    9: (0.0, -1.669569e-01, 1.574782e-02, 1.595154e-01, -2.465203e-01, 2.192072e-01, -1.036919e-01, 1.881833e-02),
    10: (0.0, -1.043962e-01, -5.502716e-02, 6.822856e-02, -2.111192e-02, 1.83753e-03, 2.25484e-04, -3.591815e-05),
    11: (0.0, -1.013157e-01, 5.190912e-02, -4.330722e-02, 1.893142e-02, -3.705344e-03, 2.539463e-04, 2.281698e-06),
    12: (0.0, -1.212251e-01, 1.930965e-01, -1.594092e-01, 6.759275e-02, -1.543103e-02, 1.818878e-03, -8.719303e-05),
    13: (0.0, -1.253158e-01, 1.01008e-01, -5.545303e-02, 1.79125e-02, -3.363726e-03, 3.461267e-04, -1.511433e-05),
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
