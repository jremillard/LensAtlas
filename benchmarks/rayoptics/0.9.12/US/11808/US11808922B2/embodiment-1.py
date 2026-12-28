"""US11808922B2/embodiment-1: wide-angle lens, 6 elements, 2.259 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 2.259 / 2.2
HALF_FIELD = 58.455

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.814, None),  # 1: stop
    (22.236, 0.224, (1.5444, 55.82)),
    (3.153, 0.678, None),
    (4.94, 0.67, (1.5444, 55.82)),
    (-2.788, 0.145, None),  # 5
    (-30.524, 0.23, (1.661, 20.53)),
    (8.861, 0.149, None),
    (2.965, 0.501, (1.5444, 55.82)),
    (3.633, 0.254, None),
    (4.116, 0.632, (1.5444, 55.82)),  # 10
    (-1.155, 0.14, None),
    (1.283, 0.349, (1.661, 20.53)),
    (0.591, 0.596, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.422, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (200.0, 3.768e-01, -3.0039e-01, 2.2241e-01, -6.0946e-02, -5.271e-03, -3.9727e-02, 2.2156e-02),
    3: (-13.421, 5.7786e-01, -3.9265e-01, 1.0391e+00, -3.3352e+00, 8.3763e+00, -1.0735e+01, 4.8368e+00),
    4: (-157.75, 1.3386e-01, -7.0366e-01, 2.1227e+00, -6.9864e+00, 1.1628e+01, -9.4842e+00, -9.6038e-01),
    5: (-1.345, -1.3026e-01, -4.6383e-01, 7.1423e-01, -1.1775e+00, 3.2394e-01, 1.2782e+00, -1.2069e+00),
    6: (200.0, 2.3187e-02, -7.0043e-01, 4.1054e-01, 1.9266e+00, -6.6262e+00, 8.414e+00, -3.6183e+00),
    7: (-168.99, 8.8004e-02, -5.0189e-01, 7.2947e-01, -6.6196e-01, 2.9294e-01, 8.491e-03, -1.7742e-02),
    8: (-5.3109, -1.1226e-01, 5.5526e-02, 1.3367e-01, -2.5565e-01, 2.002e-01, -7.7556e-02, 1.1897e-02),
    9: (-58.658, -1.1196e-02, -4.6723e-01, 7.256e-01, -6.2111e-01, 3.5023e-01, -1.137e-01, 1.5338e-02),
    10: (1.6535, 2.7152e-01, -4.0767e-01, 3.4509e-01, -2.2986e-01, 8.3969e-02, -1.3628e-02, 6.9464e-04),
    11: (-7.7581, 1.8397e-01, 1.9765e-01, -4.2073e-01, 2.8023e-01, -9.7478e-02, 1.7612e-02, -1.2819e-03),
    12: (-5.3515, -1.8009e-01, 2.8841e-02, -6.4833e-02, 7.9604e-02, -4.2788e-02, 1.0878e-02, -1.0564e-03),
    13: (-3.3491, -1.6907e-01, 7.7868e-02, -2.5766e-02, 5.4543e-03, -6.695e-04, 3.5496e-05, 1.3637e-07),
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
