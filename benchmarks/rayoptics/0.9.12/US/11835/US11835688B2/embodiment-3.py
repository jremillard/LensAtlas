"""US11835688B2/embodiment-3: miniature camera lens, 6 elements, 5.945 mm, f/1.91. RayOptics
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
EPD = 5.945 / 1.91
HALF_FIELD = 41.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.307, None),  # 1: stop
    (2.559, 0.782, (1.5444, 55.82)),
    (11.721, 0.112, None),
    (9.774, 0.3, (1.67, 19.39)),
    (5.981, 0.666, None),  # 5
    (13.372, 0.405, (1.5444, 55.82)),
    (39.852, 0.436, None),
    (15.884, 0.604, (1.5876, 29.04)),
    (5.33, 0.306, None),
    (4.578, 1.609, (1.5346, 55.69)),  # 10
    (-13.98, 0.306, None),
    (5.204, 0.632, (1.5346, 55.69)),
    (1.784, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.432, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.0677, 4.7323e-03, 3.4573e-03, -1.0617e-02, 1.5522e-02, -1.4805e-02, 8.6156e-03, -3.0424e-03, 5.8595e-04, -4.693e-05),
    3: (-86.18, -3.1762e-02, 1.2852e-02, 2.1211e-03, -1.0746e-02, 1.0283e-02, -5.9874e-03, 2.1692e-03, -4.4412e-04, 3.9096e-05),
    4: (18.506, -4.8933e-02, 2.8562e-02, 1.6347e-03, -1.363e-02, 1.2598e-02, -7.1326e-03, 2.7955e-03, -6.662e-04, 7.1374e-05),
    5: (-3.0861, -1.4961e-02, 1.2513e-02, 2.2384e-02, -5.3671e-02, 6.7833e-02, -5.4527e-02, 2.7561e-02, -7.9027e-03, 9.8591e-04),
    6: (73.43, -2.5976e-02, 1.6722e-02, -4.883e-02, 8.2644e-02, -9.4473e-02, 7.0269e-02, -3.2482e-02, 8.4691e-03, -9.4029e-04),
    7: (-31.497, -3.0513e-02, 7.8311e-03, -2.419e-03, -1.3437e-02, 2.1168e-02, -1.6734e-02, 7.7396e-03, -1.9915e-03, 2.2711e-04),
    8: (-98.196, -5.0847e-02, 1.9051e-02, 1.0839e-03, -1.8368e-02, 2.0503e-02, -1.2592e-02, 4.5584e-03, -9.1206e-04, 7.8084e-05),
    9: (4.0543, -8.0249e-02, 3.1754e-02, -1.4736e-02, 5.984e-03, -2.0064e-03, 5.0587e-04, -8.4957e-05, 8.1907e-06, -3.4092e-07),
    10: (0.13691, -3.2993e-02, 1.2428e-03, 1.9794e-03, -2.4192e-03, 1.2866e-03, -4.1043e-04, 7.9777e-05, -8.6812e-06, 4.0303e-07),
    11: (-43.13, 1.5141e-03, 3.0355e-03, -2.2852e-03, 6.1691e-04, -1.0603e-04, 1.2318e-05, -9.1878e-07, 3.9203e-08, -7.2029e-10),
    12: (-39.475, -8.6609e-02, 2.6401e-02, -5.5236e-03, 8.0264e-04, -7.6325e-05, 4.6259e-06, -1.723e-07, 3.6005e-09, -3.2364e-11),
    13: (-5.7346, -4.1725e-02, 1.1551e-02, -2.3275e-03, 3.1015e-04, -2.6414e-05, 1.4183e-06, -4.6406e-08, 8.4487e-10, -6.5686e-12),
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
