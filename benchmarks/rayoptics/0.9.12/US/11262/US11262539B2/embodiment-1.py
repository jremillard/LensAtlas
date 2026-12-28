"""US11262539B2/embodiment-1: miniature camera lens, 6 elements, 4.282 mm, f/2. RayOptics 0.9.12.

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
EPD = 4.282 / 2
HALF_FIELD = 39.36

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.251, None),  # 1: stop
    (1.977, 0.363, (1.605, 69.05)),
    (4.086, 0.094, None),
    (4.445, 0.555, (1.707, 31.88)),
    (14.699, 0.044, None),  # 5
    (5.404, 0.205, (1.65, 21)),
    (2.464, 0.276, None),
    (11.691, 0.436, (1.708, 69.05)),
    (-12.683, 0.486, None),
    (-3.567, 0.432, (1.626, 27.37)),  # 10
    (-10.666, 0.119, None),
    (1.778, 0.951, (1.507, 45.14)),
    (1.555, 0.495, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.49, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.13912, -1.1569096e-02, -3.787237e-03, -1.6631967e-02, 1.2443493e-02, -9.888516e-03, 5.31422e-03, -1.529277e-03),
    3: (8.4553, -1.8679839e-02, -4.6371408e-02, 3.4598309e-02, 4.581163e-03, -1.2674806e-02, 4.30814e-03, -1.807996e-03),
    4: (2.927, 1.7686643e-02, -2.9289191e-02, 1.0354636e-02, 4.2125196e-02, -2.59473e-02, -1.077778e-03, 1.645505e-03),
    5: (-277.58, -2.6280445e-02, 1.6633688e-02, -1.3284521e-01, 7.1368906e-02, 1.5611209e-02, -1.3207632e-02, 1.027704e-03),
    6: (-3.0527, -1.3095673e-01, 3.90851e-03, -3.9897373e-02, -3.4038655e-02, 8.6871516e-02, -3.1992151e-02, 2.25597e-03),
    7: (-6.9208, -1.3030091e-02, 4.4621342e-02, -1.1960826e-01, 1.9489463e-01, -1.303988e-01, 3.2261613e-02, 1.868773e-03),
    8: (-31.737, 1.11168e-04, -2.2863387e-02, 6.5687533e-02, -5.5170634e-02, -1.185312e-03, 2.5309878e-02, -1.0395853e-02),
    9: (-183.42, 6.59308e-04, -7.4181654e-02, 1.2328766e-01, -9.9668441e-02, 4.1237358e-02, -6.523146e-03, -2.47202e-05),
    10: (-41.28, 1.3040753e-01, -2.8305455e-01, 3.9408147e-01, -4.3867579e-01, 3.0486551e-01, -1.1607974e-01, 1.7873751e-02),
    11: (-30.771, -8.94736e-02, 2.1112252e-01, -2.6296064e-01, 1.7446493e-01, -6.517873e-02, 1.27e-02, -9.94e-04),
    12: (-18.146, -8.94736e-02, 3.1108976e-02, -3.215673e-03, 2.32345e-05, 4.13e-05, 1.88e-06, -1.01e-06),
    13: (-6.2607, -1.3698098e-01, 1.538592e-02, -2.679413e-03, 1.87605e-04, 2.97e-06, -6.76e-07, -1.46e-08),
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
