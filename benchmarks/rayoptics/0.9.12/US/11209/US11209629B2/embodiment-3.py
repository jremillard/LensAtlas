"""US11209629B2/embodiment-3: miniature camera lens, 7 elements, 3.959 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 3.959 / 1.6
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.298, None),  # 1: stop
    (1.951, 0.499, (1.5473, 55.81)),
    (2.779, 0.192, None),
    (2.407, 0.507, (1.5473, 55.81)),
    (24.78, 0.259, None),  # 5
    (-3.592, 0.236, (1.6464, 23.54)),
    (-3.685, 0.306, None),
    (-3.665, 0.351, (1.5473, 55.81)),
    (-3.791, 0.077, None),
    (-9.681, 0.358, (2.1171, 18.05)),  # 10
    (22.045, 0.091, None),
    (4.661, 0.418, (2.1171, 18.05)),
    (5.588, 0.156, None),
    (1.941, 0.899, (1.5473, 55.81)),
    (1.587, 0.409, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.293, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.0090244, -3.977e-02, 5.996e-02, -1.3026e-01, 1.3138e-01, -7.1372e-02, 1.4952e-02, -7.4337e-05, 6.8331e-04, -3.8229e-04),
    3: (3.2364, -4.7039e-02, -3.0114e-02, 4.9e-03, 3.3967e-03, -6.2101e-03, -3.4913e-03, 2.6873e-03, 8.0591e-04, -7.0836e-04),
    4: (1.8612, -1.9929e-02, -5.4069e-02, 7.0599e-02, -5.5489e-02, 3.929e-02, -5.6925e-03, -2.7028e-02, 2.1558e-02, -5.3021e-03),
    5: (269.33, -7.3989e-02, 1.2444e-01, -1.647e-01, 1.4709e-01, -6.1472e-02, 3.3051e-03, -3.0407e-04, 2.8933e-03, -5.9292e-04),
    6: (7.093, -1.1896e-02, 2.7088e-01, -3.4153e-01, 2.6195e-01, -1.7897e-01, 1.1699e-01, -5.2244e-02, 1.3843e-02, -7.675e-04),
    7: (5.3692, 5.927e-02, 1.6266e-01, -2.0328e-01, 2.8427e-01, -3.8333e-01, 2.2495e-01, -6.9603e-03, -3.8348e-02, 1.0113e-02),
    8: (2.4368, -7.2543e-02, 1.0693e-01, -2.2472e-02, 2.8399e-02, -4.0066e-02, -3.7195e-02, 1.318e-02, 4.3221e-02, -2.3509e-02),
    9: (6.0157, -2.2718e-01, 3.54e-01, -3.233e-01, 2.3212e-01, -7.557e-02, -5.0844e-02, 4.4667e-02, -2.8662e-03, -2.8023e-03),
    10: (40.387, -3.1222e-02, 5.0506e-02, -8.5643e-02, 1.0564e-01, -8.0782e-02, 1.9349e-02, 8.2001e-03, -4.9274e-03, 7.0283e-04),
    11: (141.96, -8.2822e-03, -5.9418e-02, 5.8786e-02, -3.705e-02, 1.2692e-02, -2.3286e-03, -8.0864e-05, 2.5643e-04, -5.3176e-05),
    12: (-34.133, 5.4089e-02, -1.0904e-01, 6.4807e-02, -3.0078e-02, 7.2217e-03, -1.775e-04, -3.6354e-05, -4.8923e-05, 7.4855e-06),
    13: (-70.766, 1.8728e-02, -3.9103e-02, 9.1566e-03, -1.0204e-04, -1.9464e-04, 2.7582e-05, -4.059e-06, 4.7595e-07, -1.7863e-08),
    14: (-9.7955, -1.7996e-01, 6.6871e-02, -1.4147e-02, 1.6086e-03, -2.6895e-05, -6.0065e-06, -7.3994e-07, -9.8518e-09, 2.0027e-08),
    15: (-0.71667, -1.9995e-01, 8.1733e-02, -2.738e-02, 6.0607e-03, -8.3715e-04, 6.617e-05, -2.6591e-06, 5.779e-08, -2.0093e-09),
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
