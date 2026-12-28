"""US11947081B2/embodiment-2: miniature camera lens, 9 elements, 3.819 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 3.819 / 1.9
HALF_FIELD = 37.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.27, None),  # 1: stop
    (2.11, 0.414, (1.5444, 55.82)),
    (6.084, 0.052, None),
    (5.398, 0.185, (1.5444, 55.82)),
    (5.306, 0.017, None),  # 5
    (3.016, 0.321, (1.64, 23.54)),
    (2.169, 0.328, None),
    (22.165, 0.348, (1.5444, 55.82)),
    (-5.475, 0.029, None),
    (-6.569, 0.317, (1.5444, 55.82)),  # 10
    (-6.948, 0.06, None),
    (20.303, 0.335, (1.5444, 55.82)),
    (-40.39, 0.269, None),
    (-1.761, 0.254, (1.64, 23.54)),
    (-2.894, 0.01, None),  # 15
    (2.054, 0.841, (1.5444, 55.82)),
    (25.958, 0.686, None),
    (4.809, 0.279, (1.5346, 55.69)),
    (1.286, 0.25, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.149, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.44121, 7.3386e-03, -2.3796e-03, 5.955e-02, -1.7709e-01, 3.1809e-01, -3.3636e-01, 2.0391e-01, -5.8258e-02, 2.0484e-03),
    3: (-149.62, 2.8651e-02, 1.2386e-01, -4.1784e-01, -2.0057e-01, 2.2419e+00, -3.8072e+00, 3.0367e+00, -1.1904e+00, 1.8294e-01),
    4: (-274.69, 8.3386e-02, -2.098e-01, 1.142e+00, -6.1422e+00, 1.5669e+01, -2.162e+01, 1.686e+01, -6.9972e+00, 1.2038e+00),
    5: (-505.36, -4.2825e-01, 3.1987e+00, -1.2304e+01, 2.8544e+01, -4.2896e+01, 4.3001e+01, -2.8334e+01, 1.1291e+01, -2.0642e+00),
    6: (-113.18, -2.2437e-01, 2.0666e+00, -8.6375e+00, 2.1429e+01, -3.4062e+01, 3.5377e+01, -2.3581e+01, 9.2728e+00, -1.6441e+00),
    7: (-16.392, 1.0578e-01, -1.3878e-01, 2.5817e-01, -7.0459e-01, 1.607e+00, -2.3194e+00, 1.9577e+00, -8.8762e-01, 1.6842e-01),
    8: (-659.1, -4.7772e-02, -2.1842e-02, 6.2193e-02, -3.381e-01, 3.9436e-01, 1.157e-02, -2.9399e-01, 1.8146e-01, -2.8264e-02),
    9: (-82.449, -3.7214e-02, -5.1009e-01, 2.8666e+00, -6.9028e+00, 9.1217e+00, -7.2529e+00, 3.4863e+00, -9.4885e-01, 1.1547e-01),
    10: (25.94, 8.7603e-02, -8.2618e-01, 3.5799e+00, -7.8251e+00, 1.0055e+01, -8.0572e+00, 3.9797e+00, -1.1213e+00, 1.3823e-01),
    11: (7.9897, -1.142e-02, -2.6122e-01, 7.7999e-02, 5.1809e-01, -9.851e-01, 9.2319e-01, -5.1064e-01, 1.551e-01, -1.9495e-02),
    12: (-1500.0, -1.0434e-01, 2.4375e-01, -9.2079e-01, 1.5752e+00, -1.6172e+00, 1.0357e+00, -3.9427e-01, 8.0926e-02, -6.8696e-03),
    13: (721.44, -2.9556e-01, 5.6888e-01, -8.3695e-01, 8.068e-01, -5.9137e-01, 3.489e-01, -1.5167e-01, 3.9861e-02, -4.4539e-03),
    14: (0.1414, -2.5562e-02, 1.8014e-01, -1.559e-01, -6.8493e-02, 3.5131e-01, -3.6732e-01, 1.8301e-01, -4.5355e-02, 4.5093e-03),
    15: (-5.4743, -4.5379e-02, 5.2093e-02, -4.0235e-02, -3.4094e-02, 1.2822e-01, -1.1813e-01, 5.13e-02, -1.1019e-02, 9.4789e-04),
    16: (-7.9754, -2.8254e-02, -4.0133e-03, 1.5045e-02, -3.438e-02, 3.5819e-02, -2.0579e-02, 6.8571e-03, -1.2762e-03, 1.0382e-04),
    17: (127.42, 1.669e-02, -1.993e-02, 2.1527e-02, -2.6724e-02, 1.8082e-02, -6.7218e-03, 1.4181e-03, -1.6075e-04, 7.6317e-06),
    18: (-3.2894, -4.2833e-01, 2.7734e-01, -8.2751e-02, -1.6273e-02, 2.403e-02, -8.9539e-03, 1.6785e-03, -1.6317e-04, 6.6035e-06),
    19: (-5.0498, -2.0735e-01, 1.6047e-01, -8.0172e-02, 2.6493e-02, -5.9087e-03, 8.8782e-04, -8.6795e-05, 5.0082e-06, -1.2957e-07),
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
