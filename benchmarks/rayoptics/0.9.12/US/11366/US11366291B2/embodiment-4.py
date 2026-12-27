"""US11366291B2/embodiment-4: miniature camera lens, 3 elements, 2.125 mm, f/2.44. RayOptics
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
EPD = 2.125 / 2.44
HALF_FIELD = 35.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.009, None),  # 1: stop
    (1.096, 0.622, (1.5444, 55.82)),
    (-2.094, 0.248, None),
    (-0.636, 0.283, (1.6859, 31.06)),
    (-2.502, 0.223, None),  # 5
    (0.831, 0.812, (1.5444, 55.82)),
    (1.374, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.159, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.23019, -1.9026e-01, 6.9812e-01, -4.3673e+01, 8.4303e+02, -1.0024e+04, 7.2745e+04, -3.1772e+05, 7.6567e+05, -7.8759e+05),
    3: (7.9269, -7.5905e-01, -2.8194e+00, 5.7298e+01, -7.0285e+02, 5.3669e+03, -2.5485e+04, 7.3251e+04, -1.1716e+05, 8.0038e+04),
    4: (0.11935, -2.3124e+00, 2.8194e+01, -3.1053e+02, 3.0888e+03, -1.8513e+04, 6.4927e+04, -1.2733e+05, 1.1898e+05, -2.7812e+04),
    5: (3.7735, -3.0086e+00, 2.3921e+01, -1.5145e+02, 8.1572e+02, -3.0021e+03, 7.4243e+03, -1.2231e+04, 1.2341e+04, -5.7708e+03),
    6: (-9.5221, -5.1544e-01, 6.5558e-01, -4.7479e-01, 1.2654e+00, -3.6099e+00, 5.0579e+00, -3.7006e+00, 1.3822e+00, -2.0927e-01),
    7: (-0.53171, -3.6992e-01, 1.1548e-01, 8.6571e-02, -8.6016e-02, -2.6646e-03, 3.3551e-02, -1.8284e-02, 4.2734e-03, -3.8892e-04),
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
