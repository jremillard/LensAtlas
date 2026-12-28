"""US10830995B2/embodiment-2: miniature camera lens, 6 elements, 3.783 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.783 / 2.1
HALF_FIELD = 38.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (1.8642, 0.23, (1.6713, 19.24)),
    (1.316, 0.028, None),
    (1.3822, 0.594, (1.5445, 55.99)),
    (-77.1378, 0.541, None),  # 5
    (-6.415, 0.473, (1.8081, 22.76)),
    (41.5749, 0.184, None),
    (-2.5848, 0.528, (1.5449, 55.93)),
    (-1.7191, 0.03, None),
    (3.1853, 0.54, (1.5352, 56.09)),  # 10
    (-9.4498, 0.759, None),
    (-2.0434, 0.23, (1.5352, 56.09)),
    (4.1279, 0.137, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.6522, -4.3758e-02, -1.5584e-02, 1.4601e-02, -1.1954e-01, 2.2785e-01, -2.1959e-01, 8.1579e-02),
    3: (-3.7346, -8.5391e-03, 2.0807e-02, -2.4104e-01, 3.7703e-01, -3.6534e-01, 1.7706e-01, -2.7503e-02),
    4: (-4.8823, 8.7491e-02, 5.6403e-03, -1.1406e-01, 1.7755e-01, -7.5041e-02, -2.0236e-02, 1.7566e-02),
    5: (92.276, -3.6802e-02, -4.7414e-03, 1.101e-01, -2.0138e-01, 3.1396e-01, -2.4757e-01, 6.6731e-02),
    6: (29.546, -1.6979e-01, -1.0111e-02, 7.6727e-02, -3.6904e-02, -2.0017e-02, 3.7276e-02, -2.1838e-02),
    7: (96.698, -1.271e-01, 1.467e-02, 1.8517e-02, 2.6187e-03, 3.5918e-04, -5.0209e-03, 1.5296e-03),
    8: (2.5573, 9.8787e-02, -5.8546e-02, 1.7426e-02, 8.8417e-03, -1.8295e-03, -3.4247e-03, 1.4806e-03),
    9: (-3.7986, -6.197e-02, 2.4645e-02, -6.5373e-03, -2.7831e-03, -6.1168e-04, 2.0936e-04, 3.3496e-04),
    10: (1.7506, -5.0245e-02, 1.7237e-03, -2.1648e-03, -5.9065e-04, 8.9061e-05, 7.4396e-05, -1.376e-05),
    11: (18.558, 1.201e-02, -9.4258e-03, 3.0914e-04, 2.3924e-04, 4.1963e-05, 5.6658e-06, -9.6191e-07),
    12: (-0.83743, -4.7101e-02, 1.0018e-02, 1.4719e-03, -5.2587e-05, -2.8104e-05, -3.5865e-06, 8.7178e-07),
    13: (-6.9005, -6.0301e-02, 1.5231e-02, -1.7957e-03, -1.4479e-06, 1.155e-05, 7.8236e-07, -1.5891e-07),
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
