"""US12000980B2/embodiment-3: miniature camera lens, 6 elements, 2.9 mm, f/2.25. RayOptics 0.9.12.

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
EPD = 2.9 / 2.25
HALF_FIELD = 43.875

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.065, 0.332, (1.544, 56.08)),
    (3.204, 0.04, None),
    (7.365, 0.191, (1.6913, 19.24)),
    (3.588, 0.207, None),  # 5
    (138.499, 0.228, (1.6173, 26.22)),
    (-20.235, 0.206, None),
    (4.001, 0.224, (1.6497, 21.45)),
    (3.9, 0.444, None),
    (2.876, 0.402, (1.544, 56.06)),  # 10
    (-4.428, 0.358, None),
    (-1.838, 0.268, (1.5352, 56.11)),
    (1.574, 0.1, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.24, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.6126, 1.4106e-01, 3.4685e-01, -4.1913e+00, 2.7909e+01, -1.1721e+02, 2.9695e+02, -4.5245e+02, 3.6997e+02, -1.2132e+02),
    3: (4.5589, -2.415e-01, -1.0374e-01, -9.7797e-01, 1.9499e+01, -1.1991e+02, 3.8019e+02, -6.3735e+02, 5.1539e+02, -1.5725e+02),
    4: (53.278, -1.4658e-01, 4.1353e-01, -2.2177e+00, 2.8777e+01, -1.6651e+02, 5.3887e+02, -9.6499e+02, 9.038e+02, -3.654e+02),
    5: (-51.736, 2.3233e-01, 4.4565e-01, -4.9841e+00, 7.1385e+01, -5.3129e+02, 2.3435e+03, -6.108e+03, 8.756e+03, -5.3116e+03),
    6: (1500.0, -2.1959e-01, 5.8217e-01, -4.423e+00, 2.0194e+01, -7.4284e+01, 2.3338e+02, -5.657e+02, 8.4254e+02, -4.9738e+02),
    7: (622.78, -3.2913e-01, 6.0169e-01, -5.1232e-01, -2.2046e+01, 1.6861e+02, -6.3839e+02, 1.3696e+03, -1.5884e+03, 7.8345e+02),
    8: (-306.45, 6.0534e-02, -2.9113e+00, 1.9468e+01, -8.8033e+01, 2.6405e+02, -5.2384e+02, 6.5515e+02, -4.6771e+02, 1.4471e+02),
    9: (-45.019, -3.0852e-01, 4.9965e-01, -9.3205e-01, 1.4071e+00, -1.741e+00, 1.4682e+00, -7.273e-01, 1.8747e-01, -1.9318e-02),
    10: (-18.312, -2.8344e-02, -1.0994e-01, -4.4857e-02, 4.5187e-01, -8.6211e-01, 7.3052e-01, -3.0975e-01, 6.4807e-02, -5.3505e-03),
    11: (4.8536, 1.044e-02, -2.734e-01, 5.0619e-01, -2.2573e-01, -2.9679e-01, 3.9669e-01, -1.8878e-01, 4.159e-02, -3.5588e-03),
    12: (-1.7537, -8.7026e-01, 1.6542e+00, -1.5237e+00, 8.5697e-01, -3.1205e-01, 7.4163e-02, -1.1144e-02, 9.6357e-04, -3.6617e-05),
    13: (-28.809, -4.2517e-01, 6.5152e-01, -5.3092e-01, 2.6535e-01, -8.5698e-02, 1.794e-02, -2.3546e-03, 1.7642e-04, -5.7654e-06),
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
