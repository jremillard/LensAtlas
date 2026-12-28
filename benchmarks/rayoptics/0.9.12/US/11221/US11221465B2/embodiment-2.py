"""US11221465B2/embodiment-2: miniature camera lens, 6 elements, 3.545 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 3.545 / 2.3
HALF_FIELD = 42.73

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.11, None),  # 1: stop
    (2.176, 0.218, (1.5445, 55.99)),
    (2.679, 0.03, None),
    (1.761, 0.39, (1.5445, 55.99)),
    (4.795, 0.35, None),  # 5
    (-3.726, 0.258, (1.6613, 20.37)),
    (-3.798, 0.245, None),
    (-2.607, 0.391, (1.5352, 56.09)),
    (-1.987, 0.05, None),
    (-3.309, 0.22, (1.6713, 19.24)),  # 10
    (-5.914, 0.365, None),
    (1.453, 0.788, (1.5352, 56.09)),
    (1.225, 0.987, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (3.0166, 3.6722e-03, -2.9177e-02, 3.1335e-01, -1.027e+00, -1.3403e+00, 7.2914e+00, -6.2927e+00),
    3: (9.6073, 3.8005e-01, -8.2255e-01, -1.809e-01, 2.0845e+00, -1.7877e+00, 1.5519e+00, -3.4485e+00),
    4: (2.7802, 3.3792e-01, -8.7673e-01, 2.5571e-01, 1.722e+00, -1.45e+00, -1.2569e+00, 9.071e-01),
    5: (35.187, -6.3283e-02, -1.9324e-02, 6.4273e-02, -6.6761e-01, -3.4e-01, 6.9257e+00, -7.8383e+00),
    6: (-0.66864, -1.3834e-01, -5.3295e-02, 1.6094e-01, 3.1372e-01, -1.3167e+00, 4.8662e+00, -4.3069e+00),
    7: (4.6814, -2.8286e-02, -9.368e-02, 1.3233e-01, 2.0191e-01, -1.9485e-01, 4.695e-01, -3.824e-01),
    8: (-31.892, -1.2383e-01, 8.9766e-02, -2.1791e-02, -6.4757e-02, 5.4578e-03, 1.4357e-01, -1.2436e-01),
    9: (1.3964, -5.5958e-02, 8.8139e-02, 8.1826e-03, -5.9271e-03, 2.3082e-03, -9.4448e-05, -2.3292e-03),
    10: (-26.13, -3.9729e-02, -1.3049e-02, 2.4255e-03, 9.3694e-04, -2.4476e-03, 1.2293e-03, 5.0477e-04),
    11: (1.124, 1.7223e-02, -2.1059e-02, 7.327e-05, 1.0576e-03, 4.2506e-04, 1.4546e-04, -5.5281e-05),
    12: (-6.5076, -8.3096e-02, 1.1685e-02, 1.6328e-04, -4.2476e-05, -5.0167e-06, -1.8507e-06, 2.7795e-07),
    13: (-3.9041, -5.1272e-02, 8.7324e-03, -1.1414e-03, 5.4892e-05, 3.6856e-07, -8.9546e-08, 3.1506e-09),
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
