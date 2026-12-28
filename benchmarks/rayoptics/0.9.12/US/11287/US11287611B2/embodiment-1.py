"""US11287611B2/embodiment-1: miniature camera lens, 6 elements, 3.452 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 3.452 / 2.4
HALF_FIELD = 43.175

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.094, None),  # 1: stop
    (3.282, 0.287, (1.5445, 55.99)),
    (4.874, 0.249, None),
    (-13.754, 0.689, (1.5445, 55.99)),
    (-14.023, 0.086, None),  # 5
    (-27.528, 0.419, (1.6613, 20.37)),
    (36.347, 0.057, None),
    (-13.947, 0.556, (1.5352, 56.09)),
    (-1.827, 0.511, None),
    (-0.942, 0.221, (1.6713, 19.24)),  # 10
    (-1.155, 0.03, None),
    (1.123, 0.736, (1.5352, 56.09)),
    (1.055, 1.717, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (17.674, 1.1001e-01, -2.2611e-01, 1.2718e+00, -1.728e+00, -8.3205e+00, 2.8436e+01, -2.5741e+01, 0.0, 0.0),
    3: (42.448, 2.1179e-01, 3.1331e-02, -3.7657e-01, 1.3533e+00, -1.5193e+00, -1.5525e+00, 3.1549e-01, 0.0, 0.0),
    4: (176.33, -5.6382e-03, -1.0735e-01, -1.8379e-01, -3.9088e-01, 1.4511e-01, 2.7628e+00, -8.2145e+00, 0.0, 0.0),
    5: (134.66, -1.3325e-01, -2.0755e-01, -1.4111e-01, 1.5708e-01, -1.758e-01, 7.6713e-02, 2.1852e-01, 0.0, 0.0),
    6: (44.238, -1.4767e-01, -1.87e-01, -1.2138e-01, 8.4838e-02, -4.0859e-02, -1.293e-01, 3.8553e-01, 0.0, 0.0),
    7: (-35650.0, -7.2767e-02, -7.7239e-02, -2.6948e-02, 1.7845e-02, 6.7892e-03, -3.9389e-02, 3.4217e-02, 0.0, 0.0),
    8: (-38.281, -9.0488e-02, 1.9293e-02, -2.3507e-03, -4.5639e-02, -2.4089e-02, 8.7753e-02, -1.4722e-02, -2.8774e-03, -4.8914e-03),
    9: (1.0132, -1.2599e-01, 6.6148e-02, 1.7177e-02, -2.398e-03, 4.7031e-03, 3.3391e-03, -4.0262e-04, 2.7042e-04, 1.0062e-03),
    10: (-4.4635, 1.0027e-02, -9.5248e-03, 1.0171e-02, 1.7091e-04, -4.3101e-03, -1.3421e-03, 1.995e-03, -1.0571e-05, -2.005e-04),
    11: (-4.6561, 6.5449e-02, -9.0757e-03, -4.2642e-04, 4.8715e-04, 1.9325e-04, 2.0844e-05, -3.2228e-05, -2.4334e-06, -9.3644e-07),
    12: (-2.934, -4.8419e-02, 6.6034e-03, 1.4657e-04, -1.7649e-05, -4.1149e-06, -2.539e-06, 4.5058e-07, 7.7877e-09, -3.3234e-09),
    13: (-2.6968, -4.1921e-02, 8.6007e-03, -9.9657e-04, 5.6257e-05, 4.469e-07, -4.4993e-09, -2.3087e-08, -2.3518e-10, 7.2216e-11),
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
