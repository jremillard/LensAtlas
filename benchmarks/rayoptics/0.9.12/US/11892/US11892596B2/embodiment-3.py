"""US11892596B2/embodiment-3: miniature camera lens, 7 elements, 8.8 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 8.8 / 2.2
HALF_FIELD = 24.185

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.7, None),  # 1: stop
    (2.998, 0.832, (1.5444, 55.82)),
    (15.074, 0.129, None),
    (5.046, 0.21, (1.67, 19.39)),
    (3.223, 1.205, None),  # 5
    (12.602, 0.605, (1.67, 19.39)),
    (9.256, 0.536, None),
    (9.261, 0.638, (1.5346, 55.7)),
    (-41.518, 1.457, None),
    (-103.044, 0.649, (1.5844, 28.22)),  # 10
    (-18.735, 0.03, None),
    (3.286, 0.33, (1.5346, 55.7)),
    (2.763, 1.227, None),
    (-19.709, 0.376, (1.5346, 55.7)),
    (6.108, 0.3, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.767, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0013247, 4.9032e-04, -9.4029e-05, -2.9061e-05, 3.7445e-05, -1.9492e-05, 4.1458e-06, -4.1761e-07, 2.0082e-08, -3.7269e-10),
    3: (-27.573, 1.8982e-03, 1.6229e-03, -1.3162e-03, 5.0211e-04, -1.2988e-04, 2.4477e-05, -3.0647e-06, 2.124e-07, -5.9726e-09),
    4: (-5.7798, -4.5849e-03, 9.8139e-03, -4.2783e-03, 1.1752e-03, -1.8684e-04, 1.74e-05, -9.7964e-07, 0.0, 0.0),
    5: (-1.4705, -5.3115e-03, 1.1188e-02, -4.649e-03, 2.3304e-03, -1.2694e-03, 6.0768e-04, -1.9038e-04, 3.3684e-05, -2.5683e-06),
    6: (-24.441, -1.5939e-02, 2.035e-03, -2.2153e-04, 4.5002e-05, -1.3804e-05, 9.2325e-06, -1.1673e-06, 0.0, 0.0),
    7: (-34.996, -1.5964e-02, 2.2654e-03, -1.3206e-04, -8.0719e-05, 2.8077e-05, 1.8983e-07, -3.4432e-07, 0.0, 0.0),
    8: (12.32, -1.0441e-02, 1.5259e-03, 2.3703e-04, -1.7845e-04, 1.9599e-05, 2.4864e-06, -4.0174e-07, 0.0, 0.0),
    9: (90.0, -6.9378e-03, 6.7513e-04, 4.0602e-04, -1.7424e-04, 2.6647e-05, -4.0269e-06, 8.1851e-07, -6.5212e-08, 0.0),
    10: (99.0, -2.4011e-03, -1.1578e-02, 4.257e-03, -1.2745e-03, 2.7942e-04, -4.1888e-05, 3.4788e-06, -1.0366e-07, 0.0),
    11: (27.451, -7.6306e-03, -7.0958e-03, 2.9082e-03, -6.7685e-04, 8.1843e-05, -1.8878e-06, -7.8003e-07, 9.0322e-08, -2.7654e-09),
    12: (-3.5249, -5.5403e-02, 1.6235e-02, -3.1037e-03, 3.0547e-04, -1.118e-05, -1.2522e-06, 2.9598e-07, -3.4197e-08, 1.6055e-09),
    13: (-4.747, -3.7479e-02, 1.4227e-02, -3.3261e-03, 4.7003e-04, -3.9524e-05, 1.7261e-06, -1.5429e-08, -1.4957e-09, 4.014e-11),
    14: (19.264, -4.9128e-02, 1.4852e-02, -2.6004e-03, 2.018e-04, 1.8886e-05, -6.0689e-06, 5.9143e-07, -2.6647e-08, 4.6725e-10),
    15: (-0.50163, -5.0481e-02, 1.5934e-02, -3.962e-03, 7.1432e-04, -9.3737e-05, 8.6949e-06, -5.3656e-07, 1.9545e-08, -3.1331e-10),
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
