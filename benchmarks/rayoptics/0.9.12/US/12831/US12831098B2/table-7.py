"""US12831098B2/table-7: miniature camera lens, 5 elements, 2.818 mm, f/2.05. RayOptics 0.9.12.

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
EPD = 2.818 / 2.05
HALF_FIELD = 44.72

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.067, None),  # 1: stop
    (2.406, 0.822, (1.5444, 55.82)),
    (-1.821, 0.039, None),
    (-5.951, 0.193, (1.67, 19.39)),
    (3.749, 0.199, None),  # 5
    (69.075, 0.325, (1.5444, 55.82)),
    (-55.335, 0.225, None),
    (-1.141, 0.405, (1.5444, 55.82)),
    (-1.51, 0.03, None),
    (1.118, 1.058, (1.5346, 55.69)),  # 10
    (1.117, 0.653, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.182, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-10.228, 3.0366e-02, 1.8983e-01, -3.406e+00, 2.8458e+01, -1.498e+02, 4.8802e+02, -9.533e+02, 1.0199e+03, -4.59e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-6.5372, 9.4433e-01, -9.2753e+00, 5.4765e+01, -2.4403e+02, 7.9752e+02, -1.831e+03, 2.7636e+03, -2.4402e+03, 9.4888e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-13.044, 1.188e+00, -1.0855e+01, 6.9209e+01, -3.577e+02, 1.412e+03, -4.051e+03, 8.023e+03, -1.0279e+04, 7.6231e+03, -2.4827e+03, 0.0, 0.0, 0.0, 0.0),
    5: (-44.351, 4.1692e-01, -3.0731e+00, 1.4996e+01, -6.0768e+01, 1.8502e+02, -3.9521e+02, 5.4524e+02, -4.2572e+02, 1.4067e+02, -1.2005e-01, 0.0, 0.0, 0.0, 0.0),
    6: (-23107.0, 6.1622e-02, -3.0813e+00, 2.6718e+01, -2.3813e+02, 1.7243e+03, -9.1713e+03, 3.5052e+04, -9.5993e+04, 1.8779e+05, -2.5942e+05, 2.4665e+05, -1.5342e+05, 5.6202e+04, -9.1998e+03),
    7: (-1684.1, 4.6281e-01, -4.1035e+00, 2.8575e+01, -1.9011e+02, 9.6783e+02, -3.5761e+03, 9.5606e+03, -1.8608e+04, 2.64e+04, -2.7032e+04, 1.9467e+04, -9.3593e+03, 2.6981e+03, -3.5271e+02),
    8: (-2.6865, 1.2524e+00, -6.4017e+00, 3.7809e+01, -1.9737e+02, 7.6539e+02, -2.1285e+03, 4.2443e+03, -6.0843e+03, 6.2056e+03, -4.3348e+03, 1.8824e+03, -3.7236e+02, -3.4888e+01, 2.2096e+01),
    9: (-0.98391, -1.3683e+00, 1.325e+01, -9.0984e+01, 4.495e+02, -1.596e+03, 4.1011e+03, -7.6737e+03, 1.0483e+04, -1.0421e+04, 7.4441e+03, -3.7188e+03, 1.2325e+03, -2.4335e+02, 2.1651e+01),
    10: (-32.56, 3.0741e-01, -2.6078e+00, 9.6109e+00, -2.5156e+01, 4.8055e+01, -6.7037e+01, 6.831e+01, -5.0822e+01, 2.7472e+01, -1.0647e+01, 2.8779e+00, -5.1472e-01, 5.4711e-02, -2.6157e-03),
    11: (-4.7844, -1.7229e-02, -2.2449e-01, 5.426e-01, -7.6499e-01, 7.3753e-01, -5.0756e-01, 2.5339e-01, -9.2282e-02, 2.445e-02, -4.6534e-03, 6.1902e-04, -5.4587e-05, 2.8651e-06, -6.7711e-08),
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
