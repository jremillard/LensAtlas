"""US12455434B2/example-12: miniature camera lens, 8 elements, 7.706 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 7.706 / 2.3
HALF_FIELD = 37.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.184, None),  # 1: stop
    (2.706, 0.652, (1.544, 56.44)),
    (8.305, 0.052, None),
    (3.844, 0.272, (1.671, 19.24)),
    (2.834, 0.225, None),  # 5
    (7.19, 0.736, (1.544, 56.44)),
    (-137.219, 0.732, None),
    (-11.621, 0.313, (1.544, 56.44)),
    (-14.282, 0.772, None),
    (-4.224, 0.406, (1.671, 19.24)),  # 10
    (-4.727, 0.041, None),
    (-8.272, 0.582, (1.544, 56.44)),
    (-36.474, 0.162, None),
    (6.663, 0.567, (1.544, 56.44)),
    (5.338, 0.151, None),  # 15
    (2.391, 0.723, (1.544, 56.44)),
    (2.058, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 1.313, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.7841713, 2.228902e-03, 4.731734e-03, -1.456398e-04, -6.523383e-03, 8.255761e-03, -4.948596e-03, 1.612685e-03, -2.744342e-04, 1.860151e-05),
    3: (0.0, -2.24481e-02, 4.633305e-02, -3.55393e-02, 8.873395e-03, 8.24595e-03, -8.522983e-03, 3.501289e-03, -7.271088e-04, 6.194809e-05),
    4: (-1.136885, -4.567716e-02, 5.231678e-02, -4.235582e-02, 1.404717e-02, 6.573665e-03, -8.382043e-03, 3.500411e-03, -7.027808e-04, 5.693348e-05),
    5: (-3.353886, -5.609548e-03, 1.606379e-02, -3.356719e-02, 5.843088e-02, -6.361162e-02, 4.274916e-02, -1.69897e-02, 3.634347e-03, -3.202224e-04),
    6: (0.0, 2.095604e-02, -1.661441e-02, 3.053638e-02, -2.190907e-02, 3.280234e-03, 6.574788e-03, -4.798968e-03, 1.313195e-03, -1.304153e-04),
    7: (0.0, -6.371821e-03, 2.807266e-02, -5.737057e-02, 7.230491e-02, -5.135865e-02, 1.909932e-02, -2.158957e-03, -6.653109e-04, 1.650578e-04),
    8: (0.0, -4.480533e-02, 3.517213e-03, -1.136846e-02, 1.438338e-02, -9.390037e-03, 1.207884e-03, 2.126153e-03, -1.166759e-03, 1.850055e-04),
    9: (0.0, -4.409301e-02, 1.068265e-02, -8.538186e-03, -6.739032e-03, 1.904429e-02, -1.665412e-02, 7.49325e-03, -1.747067e-03, 1.677334e-04),
    10: (0.0, -7.388611e-02, 4.288317e-02, -1.865941e-02, -1.117509e-03, 6.981068e-03, -4.008637e-03, 1.007368e-03, -1.030868e-04, 1.093267e-06),
    11: (0.0, -6.990146e-02, 4.861301e-02, -2.648039e-02, 4.911187e-03, 3.378144e-03, -2.487154e-03, 6.954899e-04, -9.299849e-05, 4.920331e-06),
    12: (0.4358582, 2.999406e-02, -9.61727e-04, -1.331039e-02, 8.00572e-03, -2.661853e-03, 5.701378e-04, -8.144826e-05, 6.829472e-06, -2.586374e-07),
    13: (64.63998, -7.509482e-04, 1.61273e-02, -9.974852e-03, 2.420796e-03, -2.289368e-04, -1.648965e-05, 6.102138e-06, -5.531652e-07, 1.760849e-08),
    14: (1.230306, -2.552896e-02, 1.022573e-02, -6.600783e-03, 2.217277e-03, -4.586461e-04, 5.898244e-05, -4.487977e-06, 1.837534e-07, -3.137912e-09),
    15: (0.01596085, -2.913601e-03, -2.167818e-03, -1.541273e-03, 7.344659e-04, -1.543831e-04, 1.813675e-05, -1.208855e-06, 4.267235e-08, -6.188673e-10),
    16: (-1.156009, -1.024328e-01, 3.081518e-02, -7.602775e-03, 1.256615e-03, -1.310195e-04, 8.550551e-06, -3.398556e-07, 7.546205e-09, -7.204816e-11),
    17: (-4.969747, -5.179786e-02, 1.29475e-02, -2.66251e-03, 3.708592e-04, -3.272535e-05, 1.818334e-06, -6.211031e-08, 1.196046e-09, -9.947908e-12),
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
