"""US12566315B2/embodiment-1: telephoto lens, 4 elements, 11.781 mm, f/3.47. RayOptics 0.9.12.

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
EPD = 11.781 / 3.47
HALF_FIELD = 9.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.37, None),  # 1: stop
    (3.493, 1.63, (1.5444, 55.82)),
    (-5.152, 0.069, None),
    (-3.134, 0.88, (1.6153, 25.94)),
    (-11.329, 1.704, None),  # 5
    (-11.28, 0.75, (1.5444, 55.82)),
    (7.692, 0.05, None),
    (3.58, 0.98, (1.661, 20.53)),
    (3.867, 3.842, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 10
    (0.0, 0.925, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.78213, -6.8316e-03, -7.0974e-04, -1.0048e-03, 1.1105e-03, -8.4782e-04, 3.9447e-04, -1.1135e-04, 1.7354e-05, -1.1562e-06),
    3: (-10.09, 9.8306e-03, -1.9286e-02, 1.402e-02, 3.3538e-04, -1.0381e-02, 8.4865e-03, -3.2508e-03, 6.3425e-04, -5.091e-05),
    4: (-17.269, -9.8677e-03, 1.5071e-02, -1.8008e-02, 2.336e-02, -2.3432e-02, 1.4153e-02, -4.9847e-03, 9.5604e-04, -7.7422e-05),
    5: (-65.115, 2.9232e-02, -1.7781e-02, 1.3736e-02, -1.4583e-02, 1.0561e-02, -4.7616e-03, 1.2301e-03, -1.5017e-04, 4.4204e-06),
    6: (-7.6779, 6.1516e-02, -5.8464e-02, 1.918e-02, 4.1559e-02, -1.3021e-01, 1.7302e-01, -1.2936e-01, 5.2615e-02, -9.0372e-03),
    7: (26.096, 1.004e-01, -2.4607e-01, 5.3939e-01, -8.7721e-01, 1.0016e+00, -7.9702e-01, 4.0763e-01, -1.163e-01, 1.3687e-02),
    8: (0.16383, -6.2455e-03, -1.6169e-01, 4.4568e-01, -7.7068e-01, 9.2909e-01, -7.7052e-01, 4.0655e-01, -1.1991e-01, 1.4834e-02),
    9: (-59.355, 7.1917e-02, -2.0167e-01, 3.7432e-01, -5.2926e-01, 5.4314e-01, -3.8382e-01, 1.752e-01, -4.6186e-02, 5.3164e-03),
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
