"""US12379577B2/example-2: miniature camera lens, 7 elements, 6.72 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 6.72 / 1.8
HALF_FIELD = 39.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.9135, None),  # 1: stop
    (2.3377, 1.1523, (1.535, 55.69)),
    (7.9155, 0.0539, None),
    (7.4476, 0.3, (1.671, 19.24)),
    (4.3811, 0.488, None),  # 5
    (34.3756, 0.453, (1.614, 25.59)),
    (34.8329, 0.1807, None),
    (10.5885, 0.35, (1.671, 19.24)),
    (11.7903, 0.3203, None),
    (91.2186, 0.5509, (1.535, 55.69)),  # 10
    (-21.326, 0.7305, None),
    (4.7511, 0.56, (1.535, 55.69)),
    (16.648, 0.5895, None),
    (-7.4039, 0.7, (1.535, 55.69)),
    (3.7352, 0.4999, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.3606, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -5.071766e-04, 2.800957e-03, -3.434894e-03, 2.92423e-03, -1.566554e-03, 5.327274e-04, -1.11583e-04, 1.318848e-05, -7.131844e-07),
    3: (0.0, -3.744768e-02, 3.328478e-02, -2.13969e-02, 1.290997e-02, -7.26065e-03, 3.113649e-03, -8.640113e-04, 1.352437e-04, -9.020443e-06),
    4: (0.0, -4.471005e-02, 4.058059e-02, -2.028866e-02, 9.087988e-03, -5.067841e-03, 2.768939e-03, -9.821346e-04, 1.88792e-04, -1.492598e-05),
    5: (0.0, -6.704985e-03, 6.729788e-03, 1.00269e-02, -2.792203e-04, -1.815628e-02, 2.154539e-02, -1.125767e-02, 2.867936e-03, -2.846291e-04),
    6: (0.0, -3.284743e-03, -5.112136e-02, 1.389376e-01, -2.19891e-01, 2.17664e-01, -1.356198e-01, 5.163836e-02, -1.097315e-02, 9.981068e-04),
    7: (0.0, -2.58895e-02, -7.614853e-03, 3.533797e-02, -6.621246e-02, 6.908509e-02, -4.290024e-02, 1.569315e-02, -3.130534e-03, 2.625281e-04),
    8: (-1.0, -4.359124e-02, 2.188266e-02, -4.005407e-02, 4.045349e-02, -2.728492e-02, 1.238588e-02, -3.70244e-03, 6.644912e-04, -5.487171e-05),
    9: (-1.0, -3.818579e-02, 1.969588e-02, -2.217031e-02, 1.521899e-02, -6.688315e-03, 1.908152e-03, -3.160326e-04, 2.537403e-05, -6.220046e-07),
    10: (0.0, -4.214543e-02, 7.148699e-03, 6.774398e-03, -9.092219e-03, 5.164892e-03, -1.538876e-03, 2.517316e-04, -2.154784e-05, 7.565638e-07),
    11: (0.0, -4.568665e-02, 8.344303e-03, 2.459214e-03, -3.158697e-03, 1.54914e-03, -3.942376e-04, 5.445851e-05, -3.900925e-06, 1.13966e-07),
    12: (-0.7614288, -2.048347e-02, -5.75835e-03, 2.581139e-03, -7.951494e-04, 1.148108e-04, -4.375789e-06, -4.440542e-07, 4.186573e-08, -8.990463e-10),
    13: (0.0, -1.879396e-03, -1.058004e-02, 5.403772e-03, -1.669247e-03, 3.23225e-04, -3.86359e-05, 2.771198e-06, -1.097922e-07, 1.85328e-09),
    14: (0.0, -7.914826e-02, 2.829306e-02, -4.968755e-03, 5.547065e-04, -4.212677e-05, 2.197505e-06, -7.600936e-08, 1.576817e-09, -1.48881e-11),
    15: (-21.14714, -4.1943e-02, 1.298833e-02, -2.438848e-03, 2.920025e-04, -2.317645e-05, 1.21301e-06, -3.989311e-08, 7.412655e-10, -5.901365e-12),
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
