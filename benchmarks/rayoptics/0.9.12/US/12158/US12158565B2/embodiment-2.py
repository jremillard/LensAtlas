"""US12158565B2/embodiment-2: miniature camera lens, 7 elements, 6.747 mm, f/2.04. RayOptics
0.9.12.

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
EPD = 6.747 / 2.04
HALF_FIELD = 42.505

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.554, None),  # 1: stop
    (2.603, 0.805, (1.5444, 55.82)),
    (8.99, 0.21, None),
    (4.93, 0.35, (1.67, 19.39)),
    (3.522, 0.553, None),  # 5
    (24.847, 0.736, (1.5444, 55.82)),
    (-18.196, 0.092, None),
    (-13.475, 0.36, (1.661, 20.53)),
    (-19.468, 0.518, None),
    (21.04, 0.56, (1.6153, 25.94)),  # 10
    (153.749, 0.614, None),
    (4.986, 0.825, (1.6153, 25.94)),
    (4.338, 0.629, None),
    (-14.948, 0.665, (1.5444, 55.82)),
    (5.524, 0.319, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.353, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -1.1969e-03, 1.7637e-03, -3.3415e-03, 2.8607e-03, -1.4608e-03, 3.8269e-04, -4.3044e-05, 0.0, 0.0),
    3: (0.0, -1.842e-02, 4.3467e-03, 3.6838e-03, -7.1272e-03, 5.4953e-03, -2.3568e-03, 5.3526e-04, -5.074e-05, 0.0),
    4: (0.0, -3.3383e-02, 9.7791e-03, 5.2477e-03, -7.5058e-03, 5.1429e-03, -2.1915e-03, 5.6251e-04, -7.4729e-05, 3.3355e-06),
    5: (0.0, -1.7552e-02, 9.1173e-03, 1.8974e-03, -1.4267e-03, 4.4538e-04, -3.4512e-05, 3.4481e-06, 0.0, 0.0),
    6: (0.0, -4.7683e-03, -1.3231e-02, 3.2472e-02, -5.4171e-02, 5.4431e-02, -3.3933e-02, 1.2792e-02, -2.6748e-03, 2.3831e-04),
    7: (0.0, -3.6688e-02, 2.5435e-02, -3.1102e-02, 3.2296e-02, -2.4865e-02, 1.2483e-02, -3.8103e-03, 6.3971e-04, -4.5707e-05),
    8: (0.0, -4.4956e-02, 1.5907e-02, -1.338e-04, -8.0943e-04, -1.5869e-03, 1.7988e-03, -7.1757e-04, 1.3004e-04, -9.1457e-06),
    9: (0.0, -2.4683e-02, -8.8191e-03, 2.0099e-02, -1.7314e-02, 9.453e-03, -3.3482e-03, 7.4886e-04, -9.46e-05, 5.0579e-06),
    10: (0.0, 2.7073e-03, -1.6159e-02, 6.8039e-03, -2.1545e-03, 2.4283e-04, 2.1773e-05, -2.4906e-06, -2.3245e-06, 3.746e-07),
    11: (0.0, 1.0196e-03, -8.5943e-03, 3.7206e-03, -1.1205e-03, 1.9607e-04, -1.5724e-05, 1.0608e-07, 5.6648e-08, -2.3469e-09),
    12: (-1.0, -3.5691e-02, 1.3261e-04, -5.5689e-04, 4.6076e-04, -9.6357e-05, 9.7941e-06, -5.4202e-07, 1.5776e-08, -1.9032e-10),
    13: (0.0, -3.284e-02, 1.1382e-03, -3.5994e-05, 4.718e-05, -1.1207e-05, 1.3242e-06, -9.0307e-08, 3.3304e-09, -5.0754e-11),
    14: (0.0, -5.3681e-02, 1.8692e-02, -3.8124e-03, 4.629e-04, -3.4445e-05, 1.6001e-06, -4.5502e-08, 7.2755e-10, -5.0263e-12),
    15: (-1.0, -5.3142e-02, 1.3438e-02, -1.9837e-03, 1.792e-04, -1.0328e-05, 3.7795e-07, -8.3773e-09, 1.0074e-10, -4.9197e-13),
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
