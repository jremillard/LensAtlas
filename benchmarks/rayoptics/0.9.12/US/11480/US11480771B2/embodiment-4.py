"""US11480771B2/embodiment-4: miniature camera lens, 6 elements, 5.42 mm, f/1.87. RayOptics 0.9.12.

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
EPD = 5.42 / 1.87
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.643, None),  # 1: stop
    (1.86, 0.9, (1.5451, 55.55)),
    (4.651, 0.067, None),
    (6.023, 0.365, (1.6676, 19.44)),
    (3.849, 0.357, None),  # 5
    (11.209, 0.384, (1.582, 32.64)),
    (16.595, 0.362, None),
    (14.482, 0.32, (1.6183, 24.65)),
    (12.124, 0.578, None),
    (4.9, 0.645, (1.5427, 54.68)),  # 10
    (-7.35, 0.458, None),
    (-5.114, 0.48, (1.5396, 53.22)),
    (3.064, 0.496, None),
    (0.0, 0.21, (1.5168, 64.21)),
    (0.0, 0.37, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.30573, -8.6627e-03, 8.1125e-02, -2.5611e-01, 5.0167e-01, -6.0163e-01, 4.4557e-01, -1.9863e-01, 4.8864e-02, -5.1042e-03),
    3: (-23.556, -1.1551e-01, 2.4582e-01, -4.2118e-01, 5.0327e-01, -3.7269e-01, 1.5345e-01, -2.532e-02, -2.5753e-03, 1.0242e-03),
    4: (-44.734, -1.4767e-01, 3.5388e-01, -7.029e-01, 1.0606e+00, -1.0751e+00, 7.0535e-01, -2.8756e-01, 6.6677e-02, -6.8075e-03),
    5: (-1.3498, -1.0097e-01, 4.8968e-01, -1.6733e+00, 4.0355e+00, -6.2904e+00, 6.2391e+00, -3.794e+00, 1.2886e+00, -1.8666e-01),
    6: (36.815, -1.0031e-01, 3.2407e-01, -1.3844e+00, 3.6209e+00, -5.9616e+00, 6.1538e+00, -3.8598e+00, 1.3416e+00, -1.974e-01),
    7: (-16.273, -8.8148e-02, 2.0549e-01, -7.5186e-01, 1.7209e+00, -2.462e+00, 2.1699e+00, -1.1445e+00, 3.3046e-01, -3.9966e-02),
    8: (-60.332, -1.404e-01, 1.1146e-01, -1.3139e-01, 1.489e-01, -1.4395e-01, 9.507e-02, -3.9412e-02, 9.0665e-03, -8.5207e-04),
    9: (5.2481, -1.4496e-01, 1.0326e-01, -9.5758e-02, 8.425e-02, -5.5707e-02, 2.4491e-02, -6.5172e-03, 9.3943e-04, -5.6207e-05),
    10: (1.4509, -2.8449e-02, -1.225e-02, 1.3209e-02, -8.1802e-03, 2.5748e-03, -4.3383e-04, 4.0129e-05, -1.9153e-06, 3.6397e-08),
    11: (-4.5467, 2.0867e-02, -2.8043e-02, 2.2109e-02, -1.076e-02, 2.9855e-03, -4.8087e-04, 4.4764e-05, -2.2386e-06, 4.6596e-08),
    12: (-1.4974, -1.4269e-01, 7.6505e-02, -2.2504e-02, 4.4395e-03, -5.921e-04, 5.1892e-05, -2.8346e-06, 8.6817e-08, -1.1299e-09),
    13: (-22.888, -7.5695e-02, 3.3114e-02, -9.3655e-03, 1.6223e-03, -1.6146e-04, 7.1121e-06, 1.1532e-07, -2.2495e-08, 5.8814e-10),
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
