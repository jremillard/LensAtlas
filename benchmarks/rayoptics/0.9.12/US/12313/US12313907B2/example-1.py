"""US12313907B2/example-1: miniature camera lens, 6 elements, 5.89 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 5.89 / 2.4
HALF_FIELD = 26.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.6408, None),  # 1: stop
    (1.4827, 0.895, (1.544, 55.86)),
    (7.3407, 0.0899, None),
    (4.7168, 0.24, (1.671, 19.48)),
    (2.2, 0.3559, None),  # 5
    (6.513, 0.27, (1.535, 55.66)),
    (4.4156, 0.4576, None),
    (5.6189, 0.243, (1.671, 19.48)),
    (6.972, 1.0239, None),
    (-16.0922, 0.335, (1.544, 55.86)),  # 10
    (4.2225, 0.09, None),
    (0.0, 0.5797, (1.671, 19.48)),
    (-13.8009, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.3068, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.6384e-04, 1.886196e-03, 3.321422e-03, -3.903985e-03, 1.868012e-03, 0.0, 0.0),
    3: (0.0, -1.032419e-01, 2.719422e-01, -2.697881e-01, 1.420983e-01, -3.253013e-02, 0.0, 0.0),
    4: (0.0, -2.778076e-01, 7.328264e-01, -9.803038e-01, 9.240218e-01, -5.936662e-01, 2.326502e-01, -4.245513e-02),
    5: (0.0, -2.559684e-01, 7.25981e-01, -8.085801e-01, 5.129072e-02, 1.971112e+00, -2.903371e+00, 1.44255e+00),
    6: (0.0, -1.92444e-01, 8.14048e-02, 1.144945e+00, -3.14772e+00, 4.456886e+00, -3.37784e+00, 1.084853e+00),
    7: (0.0, -1.893077e-01, 3.799443e-01, -2.391491e-01, 2.811164e-01, -3.467526e-01, 1.657299e-01, 0.0),
    8: (0.0, -2.17267e-01, 1.979692e-01, -2.759309e-01, 4.46939e-01, -3.896058e-01, 1.559313e-01, -2.355769e-02),
    9: (0.0, -1.761129e-01, 1.603319e-01, -2.171734e-01, 3.086414e-01, -2.36499e-01, 8.61978e-02, -1.217556e-02),
    10: (0.0, -1.376172e-01, 2.785899e-02, -6.140662e-03, 8.13381e-03, -3.216751e-03, 5.147373e-04, -3.043098e-05),
    11: (0.0, -1.526294e-01, 5.920655e-02, -2.291123e-02, 6.405009e-03, -1.047944e-03, 7.644512e-05, 0.0),
    12: (0.0, -8.479018e-02, 6.349554e-02, -3.511805e-02, 1.162248e-02, -2.185163e-03, 2.237491e-04, -1.001231e-05),
    13: (0.0, -6.942928e-02, 4.183741e-02, -1.838274e-02, 4.970654e-03, -8.171856e-04, 8.009891e-05, -3.638271e-06),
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
