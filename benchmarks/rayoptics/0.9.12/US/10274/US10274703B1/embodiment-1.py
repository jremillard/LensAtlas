"""US10274703B1/embodiment-1: miniature camera lens, 6 elements, 3.548 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.548 / 2
HALF_FIELD = 44.705

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.749, None),  # 1: stop
    (2.287, 0.581, (1.535, 39.2)),
    (3.49, 0.025, None),
    (2.198, 0.306, (1.514, 70)),
    (4.598, 0.336, None),  # 5
    (-45.331, 0.303, (1.7109, 22.82)),
    (-16.14, 0.157, None),
    (-2.71, 0.689, (1.53, 70)),
    (-1.685, 0.137, None),
    (-5.591, 0.329, (1.7099, 25)),  # 10
    (-7.689, 0.212, None),
    (2.048, 0.676, (1.64, 25.95)),
    (1.369, 0.553, None),
    (0.0, 0.171, (1.5168, 64.17)),
    (0.0, 0.528, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.30241, -1.7392262e-02, 6.186151e-03, -1.86659e-02, 1.3732927e-02, -6.981671e-03, 1.636419e-03, 1.37e-04),
    3: (-2.0279, -8.6851611e-02, 3.0159553e-02, 1.6742771e-02, -3.623568e-03, -1.3726056e-02, 1.2481794e-02, -1.4739e-03),
    4: (-8.58, -1.4724063e-02, -2.2250767e-02, 4.1589149e-02, 7.1406606e-02, -8.1094207e-02, 9.062228e-03, -3.8627779e-02),
    5: (15.292, -4.7422328e-02, -7.0328139e-02, -2.7508232e-02, 9.2006997e-02, -2.2505596e-02, -8.977458e-03, -1.4972794e-01),
    6: (-27791.0, -5.8083527e-02, -6.1196907e-02, -8.6603619e-02, -1.8697997e-02, 3.2049306e-02, 1.6980925e-02, 1.1733091e-02),
    7: (104.45, -3.3884994e-02, 6.5243071e-02, -1.5619084e-01, 1.7134849e-01, -9.3919623e-02, 2.0598927e-02, 3.88966e-04),
    8: (2.4668, 1.5461288e-02, 6.1232225e-02, 6.6131508e-02, -6.2685342e-02, -1.2602405e-02, 2.42e-02, -5.56e-03),
    9: (-0.23304, -1.560959e-03, -7.6526047e-02, 1.2970176e-01, -1.0038542e-01, 4.0201012e-02, -4.93e-03, 1.61e-05),
    10: (-7.5174, 7.5694913e-02, -2.1975967e-01, 3.7452483e-01, -4.5177179e-01, 3.09e-01, -1.11e-01, 1.61e-02),
    11: (-15.07, -1.0061442e-01, 2.2239437e-01, -2.7136247e-01, 1.76e-01, -6.47e-02, 1.26e-02, -1.02e-03),
    12: (-26.829, -1.0061442e-01, 3.3208944e-02, -2.345731e-03, -2.08949e-04, 2.00708e-05, 7.69e-06, -1.16e-06),
    13: (-8.5104, -1.3827528e-01, 1.754581e-02, -3.292377e-03, 3.39e-04, -1.85e-05, 3.73e-07, -4.01e-09),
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
