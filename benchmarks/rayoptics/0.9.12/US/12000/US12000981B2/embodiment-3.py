"""US12000981B2/embodiment-3: miniature camera lens, 8 elements, 9 mm, f/1.91. RayOptics 0.9.12.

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
EPD = 9 / 1.91
HALF_FIELD = 23.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.032, None),  # 1: stop
    (3.048, 1.55, (1.5444, 55.82)),
    (7.388, 0.05, None),
    (2.822, 0.346, (1.68, 18.4)),
    (3.143, 0.349, None),  # 5
    (108.042, 0.684, (1.5444, 55.82)),
    (-6.896, 0.05, None),
    (38.699, 0.32, (1.68, 18.4)),
    (4.66, 0.771, None),
    (-14.909, 0.38, (1.68, 18.4)),  # 10
    (-26.424, 0.523, None),
    (-5.06, 0.634, (1.68, 18.4)),
    (-3.691, 0.05, None),
    (61.223, 0.5, (1.5444, 55.82)),
    (7.817, 1.218, None),  # 15
    (951.291, 0.577, (1.5444, 55.82)),
    (8.651, 0.4, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.519, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.22602, 9.7046e-04, -1.2407e-03, 8.5568e-04, -2.8584e-04, 4.4379e-05, -2.6436e-06, 0.0, 0.0, 0.0),
    3: (4.6226, -1.8957e-01, 2.363e-01, -1.6658e-01, 7.5623e-02, -2.3095e-02, 4.7403e-03, -6.2568e-04, 4.7688e-05, -1.5849e-06),
    4: (-8.7718, -2.1173e-01, 2.6461e-01, -1.794e-01, 8.0347e-02, -2.5039e-02, 5.4154e-03, -7.6615e-04, 6.2707e-05, -2.2262e-06),
    5: (-9.7055, -1.0164e-01, 1.1878e-01, -8.4405e-02, 5.1498e-02, -2.4809e-02, 8.0992e-03, -1.6112e-03, 1.7551e-04, -8.0714e-06),
    6: (10.0, -2.082e-03, 5.323e-03, 1.0692e-02, -8.2831e-03, 2.2791e-03, -2.3298e-04, -1.459e-07, 7.7304e-07, 1.129e-08),
    7: (-16.794, 1.4761e-01, -2.4404e-01, 2.3471e-01, -1.3295e-01, 4.5314e-02, -9.3612e-03, 1.1431e-03, -7.5706e-05, 2.0921e-06),
    8: (7.882, 1.0864e-01, -2.8947e-01, 3.1908e-01, -2.0101e-01, 7.8157e-02, -1.9147e-02, 2.8902e-03, -2.4546e-04, 8.9459e-06),
    9: (-6.8699, -1.0133e-02, -5.0898e-02, 6.9023e-02, -4.029e-02, 1.2642e-02, -2.1438e-03, 1.6203e-04, -1.563e-06, 0.0),
    10: (19.213, -5.6241e-03, -3.4681e-02, 2.2231e-02, -4.3664e-03, -7.8005e-04, 2.3299e-04, 0.0, 0.0, 0.0),
    11: (3.5347, 6.3197e-03, -4.0093e-02, 2.6301e-02, -1.0399e-02, 4.0947e-03, -1.5466e-03, 3.4071e-04, -2.8859e-05, 0.0),
    12: (-3.5142, 3.8791e-02, -3.9622e-02, 1.1019e-02, 3.9623e-03, -6.6516e-03, 3.7299e-03, -1.0961e-03, 1.6261e-04, -9.4768e-06),
    13: (-5.2432, -9.1301e-03, 3.1365e-03, -4.4722e-03, 1.9478e-03, -1.0028e-03, 4.3014e-04, -9.2953e-05, 7.3826e-06, 0.0),
    14: (10.0, -1.0256e-01, 4.3285e-02, -1.3688e-02, 9.5503e-04, 7.1454e-04, -1.8762e-04, 1.1133e-05, 4.4348e-07, 0.0),
    15: (-3.9755, -7.2259e-02, 2.8214e-02, -1.0879e-02, 3.1696e-03, -6.1377e-04, 7.4406e-05, -5.1368e-06, 1.5337e-07, 0.0),
    16: (10.008, -1.8911e-02, 7.3782e-03, -3.7543e-03, 1.1157e-03, -1.9391e-04, 2.0749e-05, -1.3592e-06, 5.0148e-08, -7.9735e-10),
    17: (-23.168, -2.1296e-02, 7.2738e-03, -2.7559e-03, 6.4636e-04, -9.4249e-05, 8.692e-06, -4.9417e-07, 1.5735e-08, -2.1298e-10),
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
