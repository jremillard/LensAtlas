"""US11966026B2/embodiment-4: miniature camera lens, 9 elements, 7.65 mm, f/2. RayOptics 0.9.12.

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
EPD = 7.65 / 2
HALF_FIELD = 38.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.82, None),  # 1: stop
    (-8.754, 0.2, (1.6479, 21.96)),
    (5.627, 0.034, None),
    (3.482, 0.288, (1.6331, 23.86)),
    (10.045, 0.03, None),  # 5
    (5.003, 1.089, (1.5444, 55.82)),
    (-43.481, 0.39, None),
    (7.476, 0.445, (1.6359, 23.82)),
    (27.23, 1.537, None),
    (34.679, 0.25, (1.6153, 25.94)),  # 10
    (18.877, 0.592, None),
    (-341.985, 1.089, (1.5346, 55.69)),
    (-15.485, 0.03, None),
    (19.967, 0.274, (1.661, 20.53)),
    (5.177, 0.12, None),  # 15
    (2.616, 1.366, (1.5661, 37.71)),
    (4.342, 2.117, None),
    (-14.332, 0.472, (1.6701, 19.39)),
    (8.437, 0.2, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.142, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-82.135, -7.8623e-04, 5.1748e-03, -3.4058e-03, 1.49e-03, -4.649e-04, 1.0025e-04, -1.4021e-05, 1.1337e-06, -3.9805e-08),
    3: (5.2923, -5.7612e-02, 4.8368e-02, -2.904e-02, 1.2576e-02, -3.8395e-03, 7.6152e-04, -8.6498e-05, 3.901e-06, 5.7032e-08),
    4: (1.3612, -6.0358e-02, 3.9276e-02, -2.3013e-02, 9.9258e-03, -3.1221e-03, 6.3202e-04, -6.8521e-05, 1.6833e-06, 2.229e-07),
    5: (7.6071, 2.1383e-02, -1.855e-02, 1.5118e-02, -9.3919e-03, 3.9291e-03, -1.1054e-03, 2.0477e-04, -2.2866e-05, 1.1736e-06),
    6: (3.6982, 1.2778e-03, -5.9521e-03, 5.893e-03, -4.0937e-03, 1.6158e-03, -3.6661e-04, 4.4384e-05, -2.0833e-06, -3.6792e-08),
    7: (-75.492, -3.7933e-03, 9.8363e-04, -4.4891e-04, 1.6103e-04, -4.5928e-05, 5.2545e-06, 9.0306e-07, -2.5055e-07, 7.5101e-09),
    8: (-29.998, 2.0564e-03, -2.1157e-03, 4.7906e-04, -1.2989e-04, 3.0524e-05, -2.4455e-06, -6.5681e-07, 3.575e-07, -4.2809e-08),
    9: (-14.803, -6.8795e-03, -1.0172e-04, -6.1153e-04, 6.7191e-04, -4.1688e-04, 1.622e-04, -3.7872e-05, 4.9884e-06, -2.8222e-07),
    10: (167.0, 6.3092e-04, -2.0789e-03, 2.8727e-04, 1.4133e-04, -8.1631e-05, 1.9784e-05, -2.7405e-06, 2.2109e-07, -8.7848e-09),
    11: (51.048, 4.3784e-03, -2.347e-03, 4.3092e-04, 5.6218e-05, -3.775e-05, 7.2783e-06, -7.719e-07, 5.2134e-08, -2.1557e-09),
    12: (76.465, -2.8732e-04, 6.0802e-04, -5.2705e-04, 1.0261e-04, 3.1198e-06, -4.6007e-06, 8.3511e-07, -7.1703e-08, 2.5843e-09),
    13: (31.11, -5.0102e-02, 2.8922e-02, -1.3502e-02, 4.4192e-03, -1.0115e-03, 1.5887e-04, -1.6343e-05, 9.915e-07, -2.6972e-08),
    14: (-259.7, -1.7189e-02, 9.2911e-03, -4.651e-03, 1.5935e-03, -3.5852e-04, 5.2151e-05, -4.7837e-06, 2.5296e-07, -5.9e-09),
    15: (-63.06, 2.2792e-03, -4.6128e-03, 1.8384e-03, -3.5895e-04, 4.0134e-05, -2.6817e-06, 1.0565e-07, -2.2612e-09, 2.0266e-11),
    16: (-13.222, 1.926e-05, -3.7132e-03, 9.9887e-04, -1.6995e-04, 1.8697e-05, -1.2486e-06, 5.1163e-08, -1.3499e-09, 1.9945e-11),
    17: (-3.9091, 3.5794e-04, -7.9365e-04, 1.0238e-04, -7.3189e-06, 3.3314e-07, -9.8556e-09, 1.8309e-10, -1.9388e-12, 8.8618e-15),
    18: (0.87197, -1.4803e-02, 3.2306e-03, -3.5851e-04, 2.5482e-05, -1.204e-06, 3.7516e-08, -7.3942e-10, 8.3451e-12, -4.107e-14),
    19: (-37.349, -6.8652e-03, 1.026e-03, -8.9352e-05, 4.74e-06, -1.6097e-07, 3.4543e-09, -4.4517e-11, 3.1066e-13, -8.9624e-16),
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
