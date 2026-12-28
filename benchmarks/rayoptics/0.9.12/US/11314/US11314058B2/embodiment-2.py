"""US11314058B2/embodiment-2: miniature camera lens, 6 elements, 3.53 mm, f/1.87. RayOptics 0.9.12.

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
EPD = 3.53 / 1.87
HALF_FIELD = 39.325

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.259, None),  # 1: stop
    (1.616, 0.507, (1.5457, 55.95)),
    (1.67, 0.064, None),
    (1.55, 0.223, (1.6672, 20.41)),
    (1.46, 0.134, None),  # 5
    (3.642, 0.39, (1.5457, 55.95)),
    (3.435, 0.029, None),
    (2.969, 0.361, (1.5456, 56.03)),
    (-61.636, 0.433, None),
    (3.125, 0.503, (1.5457, 55.95)),  # 10
    (-17.689, 0.613, None),
    (5.362, 0.511, (1.5456, 56.03)),
    (1.528, 0.349, None),
    (0.0, 0.21, (1.5183, 64.17)),
    (0.0, 0.303, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.64247, -3.3199e-02, 4.198e-02, -1.5665e-01, 3.0287e-01, -3.3347e-01, 1.8131e-01, -3.3068e-02),
    3: (-15.37, -8.8843e-02, 2.2685e-01, -3.2467e-01, 4.0426e-01, -2.3458e-01, -2.5082e-02, 1.1093e-01),
    4: (-4.1362, -4.3001e-01, 5.4319e-01, -2.8465e-01, -5.0479e-03, 7.1086e-02, -1.4326e-01, 1.2103e-01),
    5: (-1.0619, -2.0951e-01, 3.1978e-01, -4.7051e-01, 1.3338e+00, -2.4745e+00, 2.1938e+00, -7.5181e-01),
    6: (10.097, -3.2107e-02, -3.3755e-02, 1.3429e-01, -8.5953e-01, 1.6569e+00, -1.387e+00, 4.9525e-01),
    7: (-54.939, -3.5391e-01, -1.2601e-01, 1.5107e+00, -2.8355e+00, 2.531e+00, -1.1524e+00, 2.9989e-01),
    8: (2.7633, -6.7116e-01, 4.3158e-01, 1.3778e-01, 4.7213e-01, -1.8538e+00, 1.7866e+00, -5.5089e-01),
    9: (3278.7, -2.6738e-01, 5.6888e-02, 3.1058e-01, -4.2106e-01, 2.1985e-01, -5.0493e-02, -7.9907e-04),
    10: (-40.713, -9.8123e-03, -1.5654e-01, -6.5195e-02, 3.5368e-01, -3.4218e-01, 1.4411e-01, -2.2926e-02),
    11: (22.672, -7.7904e-02, -1.3936e-02, -9.0027e-02, 1.5422e-01, -8.1233e-02, 1.7833e-02, -1.2711e-03),
    12: (-640.88, -3.0381e-01, 1.3287e-01, 2.1888e-03, -1.5558e-02, 4.4223e-03, -4.6416e-04, 1.0947e-05),
    13: (-11.066, -1.6273e-01, 1.2153e-01, -5.275e-02, 1.4648e-02, -2.5625e-03, 2.5552e-04, -1.0969e-05),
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
