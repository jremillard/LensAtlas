"""US10558016B2/embodiment-2: miniature camera lens, 6 elements, 3.763 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.763 / 2.2
HALF_FIELD = 38.26

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (2.446, 0.235, (1.5352, 56.09)),
    (1.5, 0.067, None),
    (1.057, 0.3, (1.5935, 67)),
    (1.784, 0.263, None),  # 5
    (2.627, 0.238, (1.6713, 19.24)),
    (1.754, 0.202, None),
    (5.486, 0.792, (1.5352, 56.09)),
    (-2.243, 0.702, None),
    (-3.31, 0.4, (1.9229, 20.88)),  # 10
    (-5.653, 0.172, None),
    (1.18, 0.587, (1.5352, 56.09)),
    (0.96, 0.533, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.49453, -3.7471e-02, 1.1328e-01, -6.3852e-02, 5.9943e-02, -4.8052e-02, 1.6684e-01, -9.3699e-02),
    3: (-8.4725, -2.4609e-01, 2.7962e-01, 2.434e-01, -5.3931e-01, 3.6832e-02, 7.4482e-01, -3.4754e-01),
    4: (0.01008, -4.5393e-01, 2.035e-01, -1.7812e-01, -1.3347e-01, 1.051e-01, 1.7503e-01, -1.9225e-01),
    5: (0.70189, 1.6462e-02, -2.7663e-01, 1.275e-01, 1.4378e-02, -3.3703e-02, -7.9393e-02, 3.212e-02),
    6: (-0.30106, -2.4139e-01, 1.3992e-01, 1.445e-02, -1.1451e-02, -1.9453e-02, -8.337e-03, 3.3905e-03),
    7: (-0.35581, -2.7246e-01, 1.8626e-01, -4.8491e-02, -3.9056e-03, -5.3917e-03, 3.8405e-03, 4.5249e-03),
    8: (-16.431, -1.3818e-02, -1.4985e-03, 2.5899e-02, -1.2678e-02, -5.6624e-03, 1.0134e-03, 1.0401e-03),
    9: (-0.60447, -1.518e-02, -1.542e-03, 1.0622e-02, 1.8252e-03, -7.248e-04, -3.5754e-04, -3.3752e-04),
    10: (-70.563, -2.7243e-02, 4.6854e-03, 2.934e-04, 8.5231e-04, 1.2733e-04, -1.4779e-04, 1.7132e-05),
    11: (3.1877, 1.8939e-02, -1.0546e-02, 3.9861e-03, -3.0263e-04, 4.5535e-05, 5.1502e-05, -1.5076e-05),
    12: (-6.4948, -9.68e-02, 1.559e-02, -2.725e-03, 2.3415e-04, 7.6987e-05, 1.1901e-05, -3.998e-06),
    13: (-3.7797, -5.6354e-02, 1.1731e-02, -1.7189e-03, 8.1871e-05, 1.3477e-05, -2.3473e-06, 1.0093e-07),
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
