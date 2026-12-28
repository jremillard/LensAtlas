"""US11867882B2/embodiment-3: miniature camera lens, 8 elements, 7.997 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 7.997 / 2.4
HALF_FIELD = 22.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.347, None),  # 1: stop
    (2.905, 0.857, (1.5444, 55.82)),
    (-9.438, 0.07, None),
    (172.69, 0.304, (1.661, 20.53)),
    (-20.922, 0.062, None),  # 5
    (-10.164, 0.362, (1.5444, 55.82)),
    (-18.477, 0.05, None),
    (-4.185, 0.23, (1.64, 23.54)),
    (8.451, 0.116, None),
    (2.283, 0.94, (1.5661, 37.71)),  # 10
    (2.196, 1.273, None),
    (-13.546, 0.579, (1.5444, 55.82)),
    (-5.347, 1.027, None),
    (-6.119, 0.533, (1.661, 20.53)),
    (-4.201, 0.03, None),  # 15
    (7.353, 0.641, (1.5346, 55.69)),
    (2.71, 0.728, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.405, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.41877, -8.6664e-04, 1.0806e-04, -7.0835e-04, 7.3274e-04, -6.8863e-04, 4.3056e-04, -1.5873e-04, 3.2148e-05, -2.6804e-06),
    3: (-53.773, 1.1518e-02, -2.1394e-02, 2.52e-02, -1.8693e-02, 1.0056e-02, -3.8938e-03, 1.0058e-03, -1.4842e-04, 9.0799e-06),
    4: (98.362, 2.5531e-02, -4.4044e-02, 4.0162e-02, -2.7752e-02, 1.7326e-02, -9.1418e-03, 3.2558e-03, -6.4485e-04, 5.2825e-05),
    5: (60.771, 3.5643e-02, -8.1397e-02, 9.0674e-02, -6.9061e-02, 4.0665e-02, -1.8251e-02, 5.5721e-03, -9.8484e-04, 7.4403e-05),
    6: (-98.918, 2.1127e-03, -4.4573e-02, 9.779e-02, -1.0455e-01, 6.9381e-02, -2.8576e-02, 6.8267e-03, -8.0353e-04, 2.836e-05),
    7: (75.431, -5.7706e-02, 5.2073e-02, -3.5022e-02, 2.4493e-02, -1.5547e-02, 8.807e-03, -4.0332e-03, 1.1461e-03, -1.3865e-04),
    8: (-14.616, 7.7066e-02, -8.3172e-02, 4.0884e-02, 2.5567e-02, -5.3715e-02, 3.9385e-02, -1.61e-02, 3.658e-03, -3.6128e-04),
    9: (28.243, 4.6225e-02, 3.0814e-02, -1.4418e-01, 2.6897e-01, -2.9575e-01, 2.0408e-01, -8.705e-02, 2.108e-02, -2.2291e-03),
    10: (-12.408, 2.1579e-02, 1.7915e-02, -5.3796e-02, 9.2893e-02, -9.9139e-02, 6.7231e-02, -2.8165e-02, 6.6726e-03, -6.8728e-04),
    11: (-7.0585, 6.5664e-02, -3.7508e-02, 2.9769e-02, -1.8767e-02, 6.9639e-03, 1.1702e-03, -2.8321e-03, 1.3208e-03, -2.2104e-04),
    12: (57.633, -1.124e-02, -4.7636e-03, 4.9802e-03, -6.4996e-03, 5.353e-03, -2.9496e-03, 1.0489e-03, -2.2053e-04, 2.1261e-05),
    13: (5.7989, -6.4485e-03, -5.7652e-03, 5.819e-03, -5.1428e-03, 3.0866e-03, -1.2648e-03, 3.3869e-04, -5.414e-05, 3.9373e-06),
    14: (-8.554, 2.9101e-02, -3.9872e-02, 2.5687e-02, -1.3331e-02, 5.0557e-03, -1.3563e-03, 2.421e-04, -2.5754e-05, 1.228e-06),
    15: (1.275, 3.9783e-02, -4.2247e-02, 2.5194e-02, -1.0482e-02, 3.0268e-03, -6.0532e-04, 8.064e-05, -6.4771e-06, 2.378e-07),
    16: (-99.0, -4.9578e-02, 4.0563e-03, 4.7645e-03, -2.2983e-03, 5.324e-04, -7.2216e-05, 5.8115e-06, -2.5739e-07, 4.8434e-09),
    17: (-13.999, -3.2334e-02, 7.6935e-03, -1.6198e-03, 2.7656e-04, -3.9934e-05, 4.2136e-06, -2.7137e-07, 8.8538e-09, -9.7506e-11),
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
