"""US11209619B2/embodiment-1: miniature camera lens, 3 elements, 2.294 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 2.294 / 2.2
HALF_FIELD = 38.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.06, None),  # 1: stop
    (1.15, 0.462, (1.5446, 56.04)),
    (60.597, 0.262, None),
    (-0.872, 0.275, (1.6614, 20.41)),
    (-1.317, 0.378, None),  # 5
    (1.084, 0.61, (1.5352, 56.12)),
    (1.292, 0.674, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.126, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-16.761, 1.6045e+00, -1.3804e+01, 1.1118e+02, -6.1263e+02, 1.9807e+03, -3.4017e+03, 2.3101e+03),
    3: (113.6, -8.8585e-01, 9.5547e+00, -1.4087e+02, 1.1337e+03, -5.3207e+03, 1.3348e+04, -1.3743e+04),
    4: (0.23177, -1.551e+00, 1.9036e+01, -2.2981e+02, 1.7763e+03, -7.5054e+03, 1.6743e+04, -1.5548e+04),
    5: (-9.9335, -1.2056e+00, -2.4897e-01, 3.2685e+01, -1.7375e+02, 4.9791e+02, -6.9349e+02, 3.502e+02),
    6: (-8.858, -2.0187e-01, -1.3561e-01, 4.3574e-01, -3.4386e-01, 1.0088e-01, -1.8201e-03, -2.4415e-03),
    7: (-0.86872, -3.9344e-01, 9.0666e-02, 1.797e-01, -2.6684e-01, 1.6407e-01, -4.9303e-02, 5.8234e-03),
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
