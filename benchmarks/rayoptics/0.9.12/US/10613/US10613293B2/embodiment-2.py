"""US10613293B2/embodiment-2: miniature camera lens, 6 elements, 4.133 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.133 / 2.2
HALF_FIELD = 43.485

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.16, None),  # 1: stop
    (1.989, 0.519, (1.5449, 55.93)),
    (50.152, 0.037, None),
    (5.068, 0.23, (1.6713, 19.24)),
    (2.993, 0.348, None),  # 5
    (-7.552, 0.23, (1.8929, 20.36)),
    (-16.838, 0.133, None),
    (15.638, 0.577, (1.5352, 56.09)),
    (22.068, 0.481, None),
    (5.88, 0.727, (1.5352, 56.09)),  # 10
    (-1.931, 0.84, None),
    (-1.749, 0.215, (1.713, 53.87)),
    (7.575, 0.14, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.046223, -2.9411e-03, 3.3075e-03, -2.7668e-02, 1.1149e-02, 5.7022e-03, -1.0949e-02, 0.0),
    3: (-100.0, 8.625e-03, -3.5007e-02, 1.0132e-03, 2.8522e-03, 1.3387e-03, -5.0355e-03, -3.3805e-04),
    4: (1.8966, -7.5752e-03, -1.8862e-02, 1.1926e-02, 8.8579e-03, 3.2083e-04, -6.2051e-04, -6.7552e-04),
    5: (-0.1425, -2.8141e-02, -6.5583e-03, -8.0172e-03, -1.7902e-03, 1.6949e-03, 1.8291e-03, -3.4216e-03),
    6: (5.5167, -1.476e-02, -2.1066e-02, -6.2765e-03, -2.6548e-03, -3.1085e-03, -3.7424e-04, 2.2668e-03),
    7: (60.891, -9.4938e-03, 1.4678e-02, 7.7526e-03, 4.2097e-04, 1.7706e-04, -1.8883e-05, 1.4619e-04),
    8: (-636.58, -9.622e-02, 3.9815e-02, -1.6391e-03, 1.2881e-04, 1.1866e-03, -1.4036e-04, -3.6169e-04),
    9: (-381.27, -1.0709e-01, 1.289e-02, -4.954e-03, 1.2745e-03, -6.2753e-04, 1.4642e-05, 1.6139e-04),
    10: (-9.638, -2.6947e-02, 5.0498e-03, -3.022e-03, 2.313e-04, -1.3057e-05, 3.3696e-06, 6.4533e-07),
    11: (-0.48062, 4.8257e-02, 2.168e-03, -1.7299e-03, 2.108e-04, 2.3089e-05, -6.5425e-06, 3.9286e-07),
    12: (-4.5998, -3.548e-02, 6.7222e-03, 1.3428e-04, -6.1387e-05, -4.4008e-06, 8.1611e-07, -2.094e-08),
    13: (4.3978, -3.2435e-02, 3.8454e-03, -2.8634e-04, 3.0719e-06, -3.9249e-06, 8.4948e-07, -4.5913e-08),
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
