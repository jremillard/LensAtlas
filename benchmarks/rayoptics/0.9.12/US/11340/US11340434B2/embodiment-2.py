"""US11340434B2/embodiment-2: miniature camera lens, 6 elements, 3.048 mm, f/1.92. RayOptics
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
EPD = 3.048 / 1.92
HALF_FIELD = 42.425

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.075, None),  # 1: stop
    (-2.869, 0.203, (1.6781, 19.39)),
    (-2.64, 0.07, None),
    (-9.121, 0.251, (1.6682, 20.4)),
    (63.195, 0.02, None),  # 5
    (4.883, 0.435, (1.5462, 55.95)),
    (4.587, 0.048, None),
    (-14.652, 0.14, (1.6682, 20.4)),
    (8.37, 0.135, None),
    (4.457, 0.68, (1.5462, 55.95)),  # 10
    (-1.597, 1.542, None),
    (1.891, 0.301, (1.5142, 56.26)),
    (1.821, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 1.104, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-10.6, 4.930619e-03, 1.99656486e-01, -1.06868243e-01, 1.44912826e-01, -3.71487747e-01, 4.32489232e-01, -1.59327566e-01),
    3: (-5.7, 4.924662e-03, 3.82470936e-01, -4.4260709e-01, 4.60528075e-01, -1.91475311e-01, -3.04241434e-01, 3.84686639e-01),
    4: (-104000000000000000.0, -1.33280925e-01, 1.27303984e-01, -3.58065292e-01, 1.41838514e-01, 1.27213478e-01, -2.4855958e-01, 1.18819526e-01),
    5: (202.0, -1.69854945e-01, 2.11671466e-01, -9.0026002e-01, 1.606432981e+00, -1.762648038e+00, 1.220453018e+00, -4.05320945e-01),
    6: (-271.0, 3.9850469e-02, -2.06867257e-01, 3.73971691e-01, -8.72480395e-01, 1.524074675e+00, -1.393449553e+00, 4.96732805e-01),
    7: (-3170000000000000.0, -3.15629397e-01, -1.50267058e-01, 1.245950022e+00, -2.464918695e+00, 2.440640555e+00, -1.332825326e+00, 3.58537082e-01),
    8: (-3260.0, -4.24496078e-01, 1.97648887e-01, 6.3904873e-02, 5.89033172e-01, -1.849339108e+00, 1.77708847e+00, -5.53563639e-01),
    9: (43.4, -2.12419726e-01, -8.0194572e-02, 4.08265202e-01, -4.5012637e-01, 2.44482817e-01, -4.7388741e-02, -2.624747e-03),
    10: (-596000000000000.0, -8.9991112e-02, -6.625921e-02, -6.784371e-02, 2.79432499e-01, -2.43804723e-01, 1.02474269e-01, -1.8033416e-02),
    11: (-0.763, -2.9101357e-02, 4.1031309e-02, -1.13132277e-01, 1.20816376e-01, -6.5734042e-02, 1.7828974e-02, -1.856234e-03),
    12: (-7760000000000000.0, -3.03487627e-01, 1.36649077e-01, -2.5332603e-02, -1.9737965e-02, 8.261893e-03, 8.5229e-04, -8.00616e-04),
    13: (-8.15, -1.61138593e-01, 1.08404315e-01, -4.8525996e-02, 1.3903793e-02, -2.447016e-03, 2.40188e-04, -1.00131e-05),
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
