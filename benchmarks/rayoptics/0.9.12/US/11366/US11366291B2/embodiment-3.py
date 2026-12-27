"""US11366291B2/embodiment-3: miniature camera lens, 3 elements, 1.692 mm, f/2.44. RayOptics
0.9.12.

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
EPD = 1.692 / 2.44
HALF_FIELD = 38.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.026, None),  # 1: stop
    (1.04, 0.482, (1.5444, 55.82)),
    (-2.083, 0.267, None),
    (-0.59, 0.229, (1.686, 31.05)),
    (-2.071, 0.186, None),  # 5
    (0.656, 0.592, (1.5444, 55.82)),
    (1.502, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.138, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.025924, -3.2266e-01, 2.1458e-01, -3.3839e+01, 2.4403e+02, 2.9359e+03, -8.3092e+04, 7.4057e+05, -3.0745e+06, 4.9146e+06),
    3: (9.7986, -6.7624e-01, -1.7857e+01, 4.5551e+02, -7.6121e+03, 8.0986e+04, -5.4591e+05, 2.2567e+06, -5.2224e+06, 5.1742e+06),
    4: (0.11468, -2.7591e+00, 3.2334e+01, -4.2309e+02, 4.684e+03, -2.3478e+04, 2.892e+04, 1.8685e+05, -7.4816e+05, 8.092e+05),
    5: (-2.2679, -4.2336e+00, 4.0254e+01, -3.8836e+02, 3.1806e+03, -1.775e+04, 6.7647e+04, -1.6897e+05, 2.459e+05, -1.5627e+05),
    6: (-9.7471, 5.4517e-01, -6.6939e+00, 2.5968e+01, -5.8484e+01, 8.4467e+01, -7.9164e+01, 4.6442e+01, -1.5443e+01, 2.2137e+00),
    7: (-0.65132, 3.8043e-01, -3.1079e+00, 7.0375e+00, -9.0677e+00, 7.3174e+00, -3.7438e+00, 1.1742e+00, -2.0506e-01, 1.5194e-02),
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
