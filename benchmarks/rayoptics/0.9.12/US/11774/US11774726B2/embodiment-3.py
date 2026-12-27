"""US11774726B2/embodiment-3: miniature camera lens, 6 elements, 7.892 mm, f/2. RayOptics 0.9.12.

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
EPD = 7.892 / 2
HALF_FIELD = 23.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.064, None),  # 1: stop
    (2.196, 1.432, (1.5342, 66)),
    (-11.765, 0.168, None),
    (-11.974, 0.331, (1.5661, 37.71)),
    (-2197.05, 0.219, None),  # 5
    (-3.304, 0.309, (1.6153, 25.94)),
    (20.54, 0.284, None),
    (5.233, 0.292, (1.67, 19.39)),
    (9.112, 2.022, None),
    (16.072, 0.256, (1.5444, 55.82)),  # 10
    (4.586, 0.195, None),
    (485.019, 0.982, (1.6701, 19.39)),
    (-732.362, 0.25, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.541, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -3.9002e-04, -1.509e-03, 2.9304e-03, -3.1209e-03, 1.9652e-03, -7.5105e-04, 1.6956e-04, -2.0586e-05, 9.9103e-07),
    3: (-99.0, 5.6373e-02, -3.8815e-02, 2.3234e-02, -9.8006e-03, 2.6511e-03, -4.3122e-04, 4.0457e-05, -2.0159e-06, 4.1327e-08),
    4: (-65.523, 9.5329e-02, -1.0101e-01, 8.7662e-02, -5.86e-02, 2.958e-02, -1.0548e-02, 2.4847e-03, -3.365e-04, 1.9459e-05),
    5: (-99.0, 1.6225e-02, -4.6006e-02, 7.6339e-02, -7.8557e-02, 5.8238e-02, -2.8886e-02, 8.6264e-03, -1.2586e-03, 4.7872e-05),
    6: (1.4957, 3.646e-02, 1.1416e-01, -1.8384e-01, 1.7354e-01, -1.0848e-01, 4.4239e-02, -1.102e-02, 1.4816e-03, -8.0417e-05),
    7: (30.034, -1.315e-02, 1.7822e-01, -2.6292e-01, 2.425e-01, -1.6026e-01, 7.3687e-02, -2.227e-02, 3.8701e-03, -2.8507e-04),
    8: (-10.23, -1.4163e-01, 8.7249e-02, -9.0382e-02, 5.6051e-02, -6.5441e-03, -2.3696e-02, 2.1636e-02, -8.0907e-03, 1.1366e-03),
    9: (18.043, -8.3279e-02, 2.4079e-02, 5.3961e-03, -3.8401e-02, 6.0684e-02, -4.9176e-02, 2.3004e-02, -5.6728e-03, 5.5662e-04),
    10: (-4.1014, -4.557e-02, -7.8772e-03, 6.9696e-03, -1.683e-03, 2.0635e-04, -1.2241e-05, 1.8153e-07, 1.2594e-08, -4.2875e-10),
    11: (1.4547, -3.8305e-02, -7.5599e-03, 8.1892e-03, -3.3458e-03, 7.5303e-04, -9.9122e-05, 7.5098e-06, -3.0088e-07, 4.9163e-09),
    12: (99.0, -1.454e-02, 7.9348e-03, -2.7155e-03, 3.7798e-04, -2.5892e-05, 9.7404e-07, -2.0638e-08, 2.32e-10, -1.0805e-12),
    13: (-99.0, -3.0446e-02, 9.7514e-03, -3.1901e-03, 8.9138e-04, -1.9168e-04, 2.7317e-05, -2.3986e-06, 1.176e-07, -2.4434e-09),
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
