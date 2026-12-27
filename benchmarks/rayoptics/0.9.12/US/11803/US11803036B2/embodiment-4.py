"""US11803036B2/embodiment-4: wide-angle lens, 6 elements, 2.851 mm, f/2.24. RayOptics 0.9.12.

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
EPD = 2.851 / 2.24
HALF_FIELD = 55.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.791, None),  # 1: stop
    (4.387, 0.299, (1.5346, 55.69)),
    (2.186, 0.703, None),
    (3.216, 0.638, (1.5444, 55.82)),
    (-3.877, 0.32, None),  # 5
    (8.768, 0.326, (1.67, 19.39)),
    (3.225, 0.176, None),
    (23.13, 1.173, (1.5444, 55.82)),
    (-1.454, 0.021, None),
    (3.836, 0.244, (1.67, 19.39)),  # 10
    (3.836, 0.315, None),
    (1.202, 0.329, (1.5444, 55.82)),
    (0.689, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.613, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (3.2568, 1.3961e-01, 1.8129e-01, -1.1675e+00, 3.4496e+00, -6.0152e+00, 6.4641e+00, -4.1902e+00, 1.4997e+00, -2.2772e-01),
    3: (3.8484, 3.7473e-01, -1.763e+00, 1.0947e+01, -3.9036e+01, 8.0196e+01, -8.4643e+01, 2.3671e+01, 3.087e+01, -2.0868e+01),
    4: (-1.0247, 6.6883e-02, -9.2806e-01, 7.8557e+00, -4.2395e+01, 1.4333e+02, -3.0648e+02, 4.0125e+02, -2.935e+02, 9.16e+01),
    5: (12.206, -1.4939e-01, 8.1105e-02, 6.8696e-01, -6.6253e+00, 2.4169e+01, -4.8668e+01, 5.6495e+01, -3.5469e+01, 9.3e+00),
    6: (-92.87, -3.1935e-01, -2.2803e-01, 2.6667e+00, -1.081e+01, 2.5153e+01, -3.6498e+01, 3.2742e+01, -1.6518e+01, 3.5713e+00),
    7: (-96.246, 1.9893e-02, -1.0015e+00, 3.5279e+00, -7.0918e+00, 8.9636e+00, -7.2644e+00, 3.6933e+00, -1.0764e+00, 1.3771e-01),
    8: (242.8, -1.8993e-02, -3.6623e-01, 1.388e+00, -2.3235e+00, 2.2588e+00, -1.3618e+00, 5.0386e-01, -1.0509e-01, 9.456e-03),
    9: (-0.80749, -2.7112e-01, 7.1454e-01, -1.0699e+00, 1.124e+00, -7.8354e-01, 3.4956e-01, -9.5086e-02, 1.4283e-02, -9.0607e-04),
    10: (-0.28239, -1.7454e-01, 1.3069e-01, -8.299e-02, 4.5584e-02, -2.1622e-02, 2.3322e-03, 1.8776e-03, -6.1445e-04, 5.316e-05),
    11: (-1.5526, 9.5081e-02, -3.6285e-01, 4.4384e-01, -3.12e-01, 1.3337e-01, -3.5405e-02, 5.7199e-03, -5.1579e-04, 1.9921e-05),
    12: (-6.5117, -1.5585e-01, 2.4354e-02, -8.5803e-03, 1.6136e-02, -9.1373e-03, 2.4663e-03, -3.5906e-04, 2.7389e-05, -8.647e-07),
    13: (-2.8944, -1.9227e-01, 1.2182e-01, -5.8472e-02, 1.9885e-02, -4.5287e-03, 6.6758e-04, -6.1068e-05, 3.1543e-06, -7.034e-08),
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
