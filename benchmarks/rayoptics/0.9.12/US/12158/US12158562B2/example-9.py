"""US12158562B2/example-9: miniature camera lens, 7 elements, 6.64 mm, f/1.88. RayOptics 0.9.12.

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
    (3.0929, 0.6673, (1.535, 55.69)),  # 1
    (5.4291, 0.1084, None),
    (0.0, 0.0458, None),  # 3: stop
    (4.7272, 0.6621, (1.535, 55.69)),
    (-80.5275, 0.03, None),  # 5
    (11.2442, 0.3, (1.671, 19.24)),
    (4.7684, 0.6022, None),
    (-76.2161, 0.4652, (1.535, 55.69)),
    (-12.265, 0.4303, None),
    (-5.4785, 0.3666, (1.661, 20.37)),  # 10
    (216.2442, 0.2179, None),
    (3.1275, 1.1835, (1.614, 25.59)),
    (12.1423, 0.6942, None),
    (4.1595, 0.6849, (1.535, 55.69)),
    (1.9863, 0.35, None),  # 15
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 1.011, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, -1.082919e-02, 3.068096e-03, -1.122065e-02, 1.106684e-02, -6.981223e-03, 2.69557e-03, -6.146751e-04, 7.69076e-05, -4.103457e-06),
    2: (-61.71025, 2.341295e-02, -6.247477e-02, 6.485188e-02, -5.43721e-02, 3.467742e-02, -1.504403e-02, 4.096644e-03, -6.273393e-04, 4.109965e-05),
    4: (-69.25505, 6.602403e-02, -1.162036e-01, 1.391246e-01, -1.241583e-01, 8.15875e-02, -3.630022e-02, 1.017234e-02, -1.613619e-03, 1.104115e-04),
    5: (0.0, 2.79524e-02, -1.081031e-01, 1.71908e-01, -1.71779e-01, 1.141987e-01, -5.081008e-02, 1.45424e-02, -2.410497e-03, 1.752302e-04),
    6: (0.0, 2.816202e-02, -1.055257e-01, 1.797845e-01, -1.915673e-01, 1.346784e-01, -6.294067e-02, 1.887132e-02, -3.271493e-03, 2.480304e-04),
    7: (0.0, 3.779441e-03, -6.571619e-03, 4.653685e-03, 5.256966e-03, -1.09065e-02, 8.10933e-03, -3.06358e-03, 5.960541e-04, -4.779545e-05),
    8: (0.0, -1.618206e-02, -5.415252e-03, 1.201932e-02, -2.496813e-02, 2.453137e-02, -1.340563e-02, 4.167818e-03, -6.65906e-04, 4.012978e-05),
    9: (0.0, -1.341715e-02, -2.184327e-03, 8.21632e-03, -1.630472e-02, 1.334949e-02, -6.006587e-03, 1.600637e-03, -2.339929e-04, 1.422813e-05),
    10: (0.0, -3.271557e-02, 3.239696e-02, -1.119915e-02, -3.929495e-03, 4.781261e-03, -1.705905e-03, 3.040698e-04, -2.772103e-05, 1.034052e-06),
    11: (0.0, -1.024616e-01, 6.617047e-02, -3.182575e-02, 1.008934e-02, -2.058336e-03, 2.969942e-04, -3.204797e-05, 2.281527e-06, -7.434213e-08),
    12: (-3.57983, -5.234976e-02, 2.537074e-02, -1.23556e-02, 3.729984e-03, -7.310702e-04, 9.479553e-05, -8.166223e-06, 4.464563e-07, -1.186e-08),
    13: (0.0, 1.246778e-02, -5.298028e-03, -6.122769e-05, 2.72795e-04, -6.483288e-05, 7.876317e-06, -5.409564e-07, 1.984812e-08, -3.02289e-10),
    14: (-13.50578, -7.40504e-02, 2.422207e-02, -6.549019e-03, 1.155692e-03, -1.251243e-04, 8.355218e-06, -3.375191e-07, 7.588373e-09, -7.306318e-11),
    15: (-5.654837, -4.196997e-02, 1.148851e-02, -2.44277e-03, 3.249714e-04, -2.636475e-05, 1.309922e-06, -3.894094e-08, 6.356537e-10, -4.373646e-12),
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
