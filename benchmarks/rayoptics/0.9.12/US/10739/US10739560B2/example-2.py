"""US10739560B2/example-2: wide-angle lens, 6 elements, 2.69 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.69 / 1.82
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.4766, (1.6142, 25.577)),  # 1
    (-5.9956, 0.02, None),
    (1.3052, 0.25, (1.6607, 20.365)),
    (0.9812, 0.2541, None),
    (0.0, 0.0723, None),  # 5: stop
    (3.4491, 0.6337, (1.5348, 55.664)),
    (-1.8585, 0.3975, None),
    (-1.0736, 0.3, (1.6607, 20.365)),
    (-2.0263, 0.0202, None),
    (-1.2985, 0.3791, (1.5443, 55.865)),  # 10
    (-1.4836, 0.02, None),
    (1.0082, 0.8803, (1.5348, 55.664)),
    (1.2991, 0.4, None),
    (0.0, 0.21, (1.5168, 64.198)),
    (0.0, 0.6087, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 1.432259e-01, -1.211465e-01, 1.379664e-01, -1.146546e-01, 6.153994e-02, -1.798073e-02, 2.102694e-03),
    2: (-1.0, 3.347359e-01, -5.383549e-01, 8.140234e-01, -8.981354e-01, 6.590858e-01, -2.85658e-01, 5.431178e-02),
    3: (0.0, -2.462888e-01, 2.477404e-01, -1.48375e+00, 3.557731e+00, -4.626762e+00, 3.253411e+00, -9.439993e-01),
    4: (0.0, -6.479659e-01, 1.831641e+00, -8.919506e+00, 2.855813e+01, -5.386613e+01, 5.308414e+01, -1.834716e+01),
    6: (0.0, -1.322072e-02, -1.46835e-01, 9.895538e-01, -5.773549e+00, 1.571873e+01, -2.166088e+01, 1.232131e+01),
    7: (0.6586469, -1.806816e-01, 2.835688e-01, -1.671818e+00, 4.52165e+00, -7.306848e+00, 6.116149e+00, -1.941399e+00),
    8: (0.0, -8.379216e-01, 2.659732e+00, -5.943567e+00, 9.826717e+00, -8.956667e+00, 4.30854e+00, -8.792719e-01),
    9: (-12.99367, -9.04288e-01, 2.958174e+00, -6.929414e+00, 9.493128e+00, -7.319193e+00, 3.061849e+00, -5.492515e-01),
    10: (0.0, 9.533473e-01, -1.479618e+00, 1.663691e+00, -1.514714e+00, 9.62016e-01, -3.480073e-01, 5.842055e-02),
    11: (0.0, -1.865154e-02, 2.458213e-01, 1.979642e-01, -7.831807e-01, 7.078698e-01, -2.717305e-01, 3.943808e-02),
    12: (-8.268465, -1.692933e-01, 9.944472e-02, -4.301596e-02, 1.368863e-02, -2.794975e-03, 3.179394e-04, -1.5116e-05),
    13: (-0.7602346, -2.719961e-01, 1.247516e-01, -4.762595e-02, 1.1999e-02, -1.907234e-03, 1.722042e-04, -6.801414e-06),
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
