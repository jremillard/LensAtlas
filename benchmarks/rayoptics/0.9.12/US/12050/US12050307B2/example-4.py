"""US12050307B2/example-4: wide-angle lens, 7 elements, 6.81 mm, f/1.94. RayOptics 0.9.12.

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
EPD = 6.81 / 1.94
HALF_FIELD = 49.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.498, None),  # 1: stop
    (2.8411, 0.6937, (1.535, 55.69)),
    (5.9931, 0.4927, None),
    (21.1512, 0.7478, (1.535, 55.69)),
    (-6.1946, 0.0501, None),  # 5
    (-11.4588, 0.36, (1.671, 19.24)),
    (127.4796, 0.58, None),
    (-7.6682, 0.5851, (1.671, 19.24)),
    (-6.8869, 0.654, None),
    (18.2205, 0.69, (1.535, 55.69)),  # 10
    (36.5828, 0.305, None),
    (7.7969, 0.7001, (1.588, 28.36)),
    (7.5866, 0.3898, None),
    (7.7692, 0.7968, (1.567, 37.4)),
    (2.5794, 0.8063, None),  # 15
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.2914, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.026673, 2.651374e-03, 2.19151e-03, -5.076291e-03, 5.248906e-03, -3.6188e-03, 1.58847e-03, -4.421654e-04, 7.068481e-05, -4.875664e-06),
    3: (0.6919271, -3.051361e-03, -4.879554e-03, 5.565526e-03, -5.332398e-03, 2.508314e-03, -4.0754e-04, -1.209236e-04, 6.215056e-05, -7.372453e-06),
    4: (0.0, -1.213014e-02, 1.127112e-03, -4.563937e-03, 5.298335e-03, -4.052767e-03, 2.042049e-03, -6.242729e-04, 1.067659e-04, -7.867808e-06),
    5: (0.0, -2.873472e-02, 2.65034e-02, -3.997809e-02, 3.796075e-02, -2.301662e-02, 8.973801e-03, -2.183165e-03, 3.013191e-04, -1.794517e-05),
    6: (0.0, -1.368988e-02, 1.931236e-02, -3.141541e-02, 2.871413e-02, -1.666231e-02, 6.339917e-03, -1.551186e-03, 2.249986e-04, -1.45732e-05),
    7: (0.0, 5.792309e-03, -1.017415e-02, 1.549429e-02, -2.033953e-02, 1.634648e-02, -8.14913e-03, 2.4696e-03, -4.174902e-04, 3.043868e-05),
    8: (0.0, -7.169511e-03, -6.956927e-03, 2.853229e-03, 3.339093e-03, -6.37054e-03, 4.24095e-03, -1.475463e-03, 2.655234e-04, -1.957805e-05),
    9: (0.0, -4.309938e-03, -9.875602e-03, 1.04482e-02, -7.800885e-03, 3.730533e-03, -1.116295e-03, 1.998174e-04, -1.926786e-05, 7.605105e-07),
    10: (0.0, 1.709826e-02, -8.545896e-03, 9.721991e-04, 9.529535e-05, -8.929378e-05, 2.344373e-05, -3.251926e-06, 2.343121e-07, -6.78721e-09),
    11: (0.0, 3.6983e-02, -1.334632e-02, 2.698313e-03, -4.047312e-04, 4.568565e-05, -3.740151e-06, 2.033731e-07, -6.398729e-09, 8.699302e-11),
    12: (0.0, 2.010212e-02, -1.293667e-02, 2.764617e-03, -3.598973e-04, 3.029798e-05, -1.632601e-06, 5.416813e-08, -1.006918e-09, 8.023128e-12),
    13: (0.0, 2.211779e-02, -1.111442e-02, 2.201826e-03, -2.686856e-04, 2.129997e-05, -1.089768e-06, 3.44656e-08, -6.092579e-10, 4.586137e-12),
    14: (0.002676217, -3.454744e-02, 7.183562e-03, -8.448403e-04, 6.306204e-05, -3.092178e-06, 9.817276e-08, -1.928263e-09, 2.122015e-11, -9.99219e-14),
    15: (-7.436516, -1.668339e-02, 2.086142e-03, -1.524582e-04, 7.59485e-06, -2.69357e-07, 6.637358e-09, -1.068819e-10, 1.005523e-12, -4.181317e-15),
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
