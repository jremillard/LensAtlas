"""US12050307B2/example-5: wide-angle lens, 7 elements, 6.82 mm, f/1.94. RayOptics 0.9.12.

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
EPD = 6.82 / 1.94
HALF_FIELD = 49.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.4787, None),  # 1: stop
    (2.844, 0.703, (1.535, 55.69)),
    (6.0091, 0.4909, None),
    (22.4781, 0.7503, (1.535, 55.69)),
    (-6.2392, 0.0502, None),  # 5
    (-12.4781, 0.3603, (1.671, 19.24)),
    (106.7042, 0.5644, None),
    (-8.121, 0.5889, (1.671, 19.24)),
    (-7.7199, 0.6566, None),
    (16.1852, 0.6906, (1.535, 55.69)),  # 10
    (36.8327, 0.3074, None),
    (7.809, 0.7042, (1.588, 28.36)),
    (7.5941, 0.388, None),
    (7.7773, 0.7955, (1.567, 37.4)),
    (2.5846, 0.8099, None),  # 15
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.2906, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.046148, 2.558942e-03, 2.295551e-03, -5.344952e-03, 5.675011e-03, -4.005219e-03, 1.793871e-03, -5.068139e-04, 8.178159e-05, -5.673736e-06),
    3: (0.3745927, -3.81659e-03, -2.008033e-03, -1.066946e-05, 8.392573e-04, -1.67285e-03, 1.352575e-03, -5.710211e-04, 1.260792e-04, -1.123664e-05),
    4: (0.0, -1.240843e-02, 2.076166e-03, -6.78681e-03, 8.029211e-03, -6.031938e-03, 2.931816e-03, -8.657996e-04, 1.43189e-04, -1.022171e-05),
    5: (0.0, -2.859595e-02, 2.692994e-02, -4.276003e-02, 4.288949e-02, -2.727152e-02, 1.108123e-02, -2.792415e-03, 3.971931e-04, -2.431012e-05),
    6: (0.0, -1.472617e-02, 2.504776e-02, -4.443533e-02, 4.515499e-02, -2.905901e-02, 1.208789e-02, -3.157209e-03, 4.73063e-04, -3.086337e-05),
    7: (0.0, 5.469154e-03, -9.567475e-03, 1.468258e-02, -1.995702e-02, 1.637776e-02, -8.279798e-03, 2.535545e-03, -4.321876e-04, 3.172806e-05),
    8: (0.0, -9.868344e-03, -1.202791e-03, -3.98432e-03, 7.222012e-03, -7.1026e-03, 3.908877e-03, -1.255331e-03, 2.176302e-04, -1.573164e-05),
    9: (0.0, -4.698027e-03, -9.943429e-03, 1.044824e-02, -7.76579e-03, 3.700942e-03, -1.105188e-03, 1.975902e-04, -1.902421e-05, 7.488352e-07),
    10: (0.0, 1.747631e-02, -9.364376e-03, 1.77153e-03, -2.986868e-04, 2.113407e-05, 5.027665e-06, -1.454756e-06, 1.402561e-07, -4.76608e-09),
    11: (0.0, 3.585004e-02, -1.228577e-02, 2.301025e-03, -3.230768e-04, 3.545583e-05, -2.941743e-06, 1.656378e-07, -5.414809e-09, 7.619134e-11),
    12: (0.0, 2.001148e-02, -1.289811e-02, 2.750561e-03, -3.574782e-04, 3.007137e-05, -1.62004e-06, 5.375518e-08, -9.994933e-10, 7.967324e-12),
    13: (0.0, 2.22366e-02, -1.121763e-02, 2.231213e-03, -2.735733e-04, 2.180898e-05, -1.122666e-06, 3.573302e-08, -6.357493e-10, 4.816536e-12),
    14: (-0.0005806662, -3.493036e-02, 7.362228e-03, -8.786474e-04, 6.644771e-05, -3.292601e-06, 1.054274e-07, -2.086004e-09, 2.31129e-11, -1.095593e-13),
    15: (-7.29556, -1.735171e-02, 2.268788e-03, -1.739548e-04, 8.975433e-06, -3.223065e-07, 7.878537e-09, -1.242247e-10, 1.137335e-12, -4.597331e-15),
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
