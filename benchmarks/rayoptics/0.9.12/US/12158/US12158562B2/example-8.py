"""US12158562B2/example-8: miniature camera lens, 7 elements, 6.64 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.64 / 1.88
HALF_FIELD = 42.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.0934, 0.6684, (1.535, 55.69)),  # 1
    (5.4306, 0.109, None),
    (0.0, 0.0459, None),  # 3: stop
    (4.7294, 0.663, (1.535, 55.69)),
    (-80.6035, 0.03, None),  # 5
    (11.2909, 0.3, (1.671, 19.24)),
    (4.7793, 0.6015, None),
    (-75.0809, 0.4671, (1.535, 55.69)),
    (-12.2393, 0.4309, None),
    (-5.4677, 0.3635, (1.661, 20.37)),  # 10
    (225.1423, 0.2181, None),
    (3.1306, 1.1847, (1.614, 25.59)),
    (12.1929, 0.6939, None),
    (4.1098, 0.6818, (1.535, 55.69)),
    (1.9754, 0.35, None),  # 15
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 1.0133, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, -1.08277e-02, 3.070605e-03, -1.121974e-02, 1.106686e-02, -6.981225e-03, 2.695582e-03, -6.146762e-04, 7.690659e-05, -4.103783e-06),
    2: (-61.6208, 2.340885e-02, -6.247675e-02, 6.48514e-02, -5.437208e-02, 3.467745e-02, -1.504401e-02, 4.096647e-03, -6.27341e-04, 4.109873e-05),
    4: (-69.26947, 6.603016e-02, -1.162014e-01, 1.391254e-01, -1.241581e-01, 8.158746e-02, -3.630027e-02, 1.017232e-02, -1.613626e-03, 1.104098e-04),
    5: (0.0, 2.794685e-02, -1.081046e-01, 1.719072e-01, -1.717793e-01, 1.141985e-01, -5.081013e-02, 1.45424e-02, -2.410505e-03, 1.752281e-04),
    6: (0.0, 2.81583e-02, -1.055276e-01, 1.797839e-01, -1.915673e-01, 1.346785e-01, -6.294062e-02, 1.887133e-02, -3.271488e-03, 2.480299e-04),
    7: (0.0, 3.774083e-03, -6.56634e-03, 4.656692e-03, 5.258504e-03, -1.090587e-02, 8.10954e-03, -3.063536e-03, 5.960457e-04, -4.781183e-05),
    8: (0.0, -1.621979e-02, -5.414382e-03, 1.202284e-02, -2.496607e-02, 2.453155e-02, -1.340572e-02, 4.167778e-03, -6.659474e-04, 4.012911e-05),
    9: (0.0, -1.340373e-02, -2.18649e-03, 8.215593e-03, -1.630493e-02, 1.334947e-02, -6.006606e-03, 1.600628e-03, -2.339968e-04, 1.422674e-05),
    10: (0.0, -3.271961e-02, 3.23962e-02, -1.119866e-02, -3.929428e-03, 4.781271e-03, -1.705902e-03, 3.040702e-04, -2.772098e-05, 1.034065e-06),
    11: (0.0, -1.024544e-01, 6.61721e-02, -3.182551e-02, 1.008937e-02, -2.058331e-03, 2.969943e-04, -3.204798e-05, 2.281527e-06, -7.434296e-08),
    12: (-3.573939, -5.234776e-02, 2.537035e-02, -1.23556e-02, 3.729984e-03, -7.310693e-04, 9.479559e-05, -8.166239e-06, 4.464557e-07, -1.186012e-08),
    13: (0.0, 1.24866e-02, -5.297555e-03, -6.122285e-05, 2.727951e-04, -6.483284e-05, 7.876321e-06, -5.409562e-07, 1.984811e-08, -3.022898e-10),
    14: (-13.61193, -7.405039e-02, 2.422202e-02, -6.549017e-03, 1.155692e-03, -1.251243e-04, 8.355218e-06, -3.375191e-07, 7.588372e-09, -7.306323e-11),
    15: (-5.660713, -4.197433e-02, 1.148835e-02, -2.442776e-03, 3.249712e-04, -2.636476e-05, 1.309921e-06, -3.894094e-08, 6.356537e-10, -4.373648e-12),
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
