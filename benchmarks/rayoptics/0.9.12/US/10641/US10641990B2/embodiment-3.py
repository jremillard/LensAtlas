"""US10641990B2/embodiment-3: miniature camera lens, 6 elements, 3.8 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.8 / 2.1
HALF_FIELD = 38.24

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (2.076, 0.24, (1.9229, 20.88)),
    (1.468, 0.05, None),
    (1.362, 0.628, (1.5445, 55.99)),
    (-16.37, 0.528, None),  # 5
    (7.3, 0.23, (1.651, 21.51)),
    (3.431, 0.413, None),
    (-2.561, 0.433, (1.882, 37.22)),
    (-2.262, 0.035, None),
    (5.278, 0.535, (1.5352, 56.09)),  # 10
    (-2.986, 0.576, None),
    (-2.347, 0.24, (1.5352, 56.09)),
    (2.704, 0.229, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-12.606, 4.8561e-02, -7.4578e-02, -5.9584e-02, 1.0859e-01, 2.1024e-02, -1.4848e-01, 8.3317e-02),
    3: (-8.519, 2.9988e-02, -2.3127e-02, -1.2263e-01, 1.0921e-01, 1.8635e-02, -8.3591e-02, 4.2904e-02),
    4: (-7.4073, 1.1636e-01, 8.678e-03, -7.2799e-02, 5.4825e-02, 1.4774e-02, -2.7768e-02, 6.5654e-03),
    5: (0.54435, -3.5839e-02, 1.7088e-02, 3.651e-02, -3.3131e-02, 2.3079e-02, -2.5569e-02, 7.2221e-03),
    6: (-0.39531, -2.9309e-01, 3.3059e-02, 6.2264e-02, -8.4747e-02, 1.8779e-02, 1.2115e-01, -9.0285e-02),
    7: (-0.014694, -2.2974e-01, 7.5662e-02, -2.995e-02, 5.5992e-03, 2.0841e-02, 4.0367e-03, -5.7505e-03),
    8: (1.3997, 9.9728e-02, -6.8969e-02, -9.8638e-05, -5.3256e-03, -4.6085e-03, 4.407e-04, 3.7023e-03),
    9: (-7.1934, -3.7103e-02, -1.4329e-03, -3.2376e-03, -4.5649e-03, -3.7668e-04, 9.6364e-04, 5.2373e-05),
    10: (-0.014017, -4.707e-02, 1.6723e-02, -1.9858e-03, -8.4485e-04, 5.7078e-05, 7.3983e-05, -1.6537e-05),
    11: (-0.0028196, 4.0767e-02, 2.0016e-04, 3.1059e-04, -1.895e-04, -5.4304e-05, -3.0491e-06, 3.5148e-06),
    12: (-4.2891, -4.9676e-02, 5.8115e-03, 1.0315e-03, 6.2839e-05, -7.1605e-06, -2.8332e-06, -1.0874e-07),
    13: (-12.167, -3.3552e-02, 3.8197e-03, -7.3783e-05, -4.0028e-05, -6.1367e-07, -7.5962e-08, 5.9555e-08),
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
