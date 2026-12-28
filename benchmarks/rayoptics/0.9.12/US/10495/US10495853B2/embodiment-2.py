"""US10495853B2/embodiment-2: miniature camera lens, 6 elements, 4.184 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.184 / 2.2
HALF_FIELD = 42.995

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.185, None),  # 1: stop
    (2.535, 0.336, (1.618, 63.4)),
    (8.898, 0.035, None),
    (1.999, 0.23, (1.6713, 19.24)),
    (1.715, 0.461, None),  # 5
    (-34.409, 0.23, (1.6713, 19.24)),
    (10.002, 0.05, None),
    (10.909, 0.647, (1.5352, 56.09)),
    (-5.118, 0.622, None),
    (16.337, 0.607, (1.5352, 56.09)),  # 10
    (-2.301, 0.821, None),
    (-2.195, 0.3, (1.7292, 54.68)),
    (7.07, 0.18, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0378, 1.8179e-02, -8.6658e-03, 1.7514e-02, 9.693e-03, -1.4321e-02, 1.3684e-02, -2.0155e-03),
    3: (-137.8, 1.6755e-02, 1.9659e-02, 6.7948e-03, 2.3748e-02, -1.0262e-02, -3.904e-02, 3.7482e-02),
    4: (0.18733, -8.3357e-02, 3.8812e-02, 1.8357e-02, -2.6349e-02, -1.5377e-02, 9.2262e-03, 1.9336e-03),
    5: (0.0, -7.3408e-02, -6.1891e-03, 3.6008e-02, -1.8956e-02, -2.0494e-02, 4.0379e-03, 5.4385e-03),
    6: (0.0, -7.3468e-02, -8.5498e-03, 8.2561e-04, -2.9448e-03, -6.0526e-03, 1.3774e-02, -1.6343e-03),
    7: (56.708, -8.7847e-02, 2.4778e-02, 6.419e-03, -1.0364e-02, 5.8715e-03, 3.9402e-04, -8.0223e-04),
    8: (38.945, -7.4766e-02, 4.1712e-02, -3.0507e-03, -1.1143e-03, 5.2404e-04, -4.8564e-04, 1.9384e-04),
    9: (-0.0090176, -6.8556e-02, 5.3753e-03, -4.4336e-03, 3.452e-03, -1.6171e-03, 2.1527e-04, 3.2156e-04),
    10: (79.186, -4.2396e-02, 9.1996e-03, -4.753e-03, 4.4998e-04, -6.6099e-05, -8.7609e-06, 3.9215e-07),
    11: (-0.63052, 2.9792e-02, 6.5853e-03, -2.1753e-03, 2.1984e-04, -6.2335e-06, -4.962e-07, 4.1553e-08),
    12: (-4.6858, -3.3304e-02, 6.8815e-03, 9.4272e-05, -6.8067e-05, -5.7361e-06, 1.4058e-06, -5.9316e-08),
    13: (3.742, -3.7005e-02, 4.2456e-03, -2.7498e-04, 4.7037e-06, -4.4337e-06, 8.2135e-07, -4.123e-08),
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
