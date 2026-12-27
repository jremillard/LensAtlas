"""US11947084B2/embodiment-3: miniature camera lens, 8 elements, 8.641 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 8.641 / 2.2
HALF_FIELD = 24.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.6, None),  # 1: stop
    (2.864, 1.05, (1.5444, 55.82)),
    (-15.078, 0.03, None),
    (15.339, 0.21, (1.67, 19.39)),
    (8.716, 0.432, None),  # 5
    (-11.309, 0.266, (1.67, 19.39)),
    (15.787, 0.888, None),
    (13.641, 0.509, (1.5346, 55.7)),
    (11.063, 0.463, None),
    (-105.432, 0.726, (1.5844, 28.22)),  # 10
    (-5.615, 0.03, None),
    (20.177, 0.24, (1.5346, 55.7)),
    (4.437, 0.804, None),
    (18.156, 0.6, (1.5346, 55.7)),
    (-30.915, 0.523, None),  # 15
    (-16.971, 0.68, (1.5346, 55.7)),
    (5.374, 0.09, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 1.066, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.40586, 1.8547e-03, 2.0921e-04, -4.1412e-05, -6.7205e-07, 4.1542e-07, -2.9897e-08, 9.9064e-10, -1.6205e-11, 1.0603e-13),
    3: (-90.0, 2.0447e-02, -2.2397e-02, 1.3625e-02, -4.8843e-03, 1.0462e-03, -1.2574e-04, 6.8111e-06, 1.0507e-09, -9.9089e-09),
    4: (7.6187, 2.4218e-02, -1.0241e-02, 1.0164e-03, 2.5841e-03, -1.5157e-03, 3.7492e-04, -4.4437e-05, 2.2189e-06, 0.0),
    5: (-2.3906, 5.5003e-03, 1.3985e-02, -1.5399e-02, 1.1245e-02, -6.0017e-03, 2.4774e-03, -7.4893e-04, 1.3598e-04, -1.0546e-05),
    6: (-90.0, -4.0191e-02, 4.3238e-02, -2.8607e-02, 1.443e-02, -5.7819e-03, 1.8269e-03, -4.3738e-04, 6.8505e-05, -5.0022e-06),
    7: (28.12, -3.8119e-02, 4.1386e-02, -2.7541e-02, 1.5469e-02, -7.1458e-03, 2.6224e-03, -6.9276e-04, 1.1531e-04, -8.9072e-06),
    8: (25.278, -3.1647e-02, 1.1896e-02, 4.9159e-04, -2.324e-03, 1.4379e-03, -5.1667e-04, 1.1998e-04, -1.6007e-05, 9.1413e-07),
    9: (-33.72, -2.2999e-02, 4.2996e-03, 3.8414e-03, -3.8601e-03, 1.8129e-03, -5.3262e-04, 9.0755e-05, -6.4839e-06, 0.0),
    10: (99.0, -1.5194e-04, -1.3765e-02, 4.707e-03, -4.2533e-04, -9.3702e-04, 5.3874e-04, -1.4185e-04, 1.4858e-05, 0.0),
    11: (-2.9534, 1.8544e-02, -3.3904e-02, 2.1117e-02, -8.8462e-03, 2.108e-03, -2.4311e-04, -8.5805e-07, 3.5076e-06, -2.6913e-07),
    12: (28.323, -9.2742e-02, 3.4424e-02, -5.8943e-03, -1.5303e-03, 6.218e-04, -2.6393e-05, -1.2392e-05, 1.7226e-06, -6.5572e-08),
    13: (-25.993, -8.4117e-02, 4.4297e-02, -1.5678e-02, 3.0728e-03, -3.4906e-04, 2.3101e-05, -8.3741e-07, 1.3802e-08, -5.0097e-11),
    14: (43.34, -1.5958e-02, -2.5708e-02, 1.2674e-02, -3.5301e-03, 6.9087e-05, 2.7517e-04, -9.2353e-05, 1.4436e-05, -9.5942e-07),
    15: (71.587, -1.2764e-03, -3.0012e-02, 1.6324e-02, -5.1556e-03, 1.0454e-03, -1.2638e-04, 8.075e-06, -2.0556e-07, -1.3203e-10),
    16: (16.996, -4.4531e-02, -9.8469e-04, 7.0281e-03, -2.3435e-03, 3.8977e-04, -3.7916e-05, 2.1859e-06, -6.9217e-08, 9.2714e-10),
    17: (-0.49526, -5.6367e-02, 1.3109e-02, -1.6147e-03, 1.1479e-05, 2.7336e-05, -4.3615e-06, 3.3359e-07, -1.3098e-08, 2.1112e-10),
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
