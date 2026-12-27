"""US10739560B2/example-3: wide-angle lens, 6 elements, 2.69 mm, f/1.82. RayOptics 0.9.12.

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
HALF_FIELD = 49.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-4.5289, 0.4208, (1.6142, 25.577)),  # 1
    (-2.582, 0.02, None),
    (1.3537, 0.2648, (1.6607, 20.365)),
    (1.03, 0.2277, None),
    (0.0, 0.1261, None),  # 5: stop
    (3.4084, 0.6237, (1.5348, 55.664)),
    (-1.8963, 0.3969, None),
    (-1.108, 0.3, (1.6607, 20.365)),
    (-2.2929, 0.0215, None),
    (-1.3959, 0.3849, (1.5163, 58.421)),  # 10
    (-1.5929, 0.02, None),
    (1.0301, 0.8811, (1.5348, 55.664)),
    (1.3471, 0.4, None),
    (0.0, 0.21, (1.5168, 64.198)),
    (0.0, 0.5958, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 1.767867e-01, -1.736935e-01, 1.718513e-01, -1.194623e-01, 5.259858e-02, -1.300566e-02, 1.362416e-03),
    2: (-1.0, 3.357545e-01, -4.913865e-01, 6.464306e-01, -5.929907e-01, 3.435122e-01, -1.122969e-01, 1.571463e-02),
    3: (0.0, -2.999942e-01, 5.099147e-01, -1.920762e+00, 4.271614e+00, -5.635129e+00, 4.053875e+00, -1.201422e+00),
    4: (0.0, -7.335992e-01, 2.436469e+00, -1.148353e+01, 3.809621e+01, -7.802054e+01, 8.737067e+01, -3.961802e+01),
    6: (0.0, -1.556505e-02, -1.207468e-01, 4.999901e-01, -2.189721e+00, 4.485661e+00, -5.49283e+00, 3.251532e+00),
    7: (0.3056868, -1.776825e-01, 1.662706e-01, -5.626883e-01, 1.492138e-01, 1.748822e+00, -3.304127e+00, 1.898396e+00),
    8: (0.0, -8.554883e-01, 2.507261e+00, -4.475403e+00, 5.896195e+00, -4.14282e+00, 1.415485e+00, -1.821261e-01),
    9: (-13.4332, -9.957579e-01, 3.378474e+00, -7.654879e+00, 1.050514e+01, -8.404342e+00, 3.704254e+00, -6.958314e-01),
    10: (0.0, 8.069601e-01, -7.965785e-01, -1.115848e-02, 8.641389e-01, -9.533548e-01, 4.575786e-01, -8.181535e-02),
    11: (0.0, 3.879057e-02, 2.187401e-01, -9.400703e-02, -1.916973e-01, 2.296693e-01, -9.245063e-02, 1.315855e-02),
    12: (-8.766421, -1.380973e-01, 2.347262e-02, 1.550108e-02, -8.545558e-03, 1.871797e-03, -2.058015e-04, 9.506637e-06),
    13: (-0.7479152, -2.51671e-01, 1.057362e-01, -3.838012e-02, 9.397965e-03, -1.456235e-03, 1.278177e-04, -4.914545e-06),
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
