"""US11644644B2/table-13: miniature camera lens, 3 elements, 1.919 mm, f/2.45. RayOptics 0.9.12.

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
EPD = 1.919 / 2.45
HALF_FIELD = 42.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.435, None),  # 1: stop
    (2.445, 0.371, (1.5444, 55.82)),
    (-6.304, 0.655, None),
    (-1.196, 0.536, (1.5444, 55.82)),
    (-0.503, 0.054, None),  # 5
    (0.881, 0.224, (1.64, 23.54)),
    (0.438, 0.629, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.263, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (8.4794, -8.2047e-01, 1.9428e+01, -3.357e+02, 3.2835e+03, -1.9302e+04, 6.9529e+04, -1.5037e+05, 1.7931e+05, -9.0635e+04),
    3: (111.92, -9.9694e-01, 3.0961e+01, -6.1536e+02, 8.0637e+03, -7.0918e+04, 4.1109e+05, -1.4907e+06, 3.0369e+06, -2.6345e+06),
    4: (-0.88805, -2.5192e-01, 2.6243e+00, -6.2254e+01, 5.5868e+02, -2.9329e+03, 9.4261e+03, -1.767e+04, 1.7569e+04, -7.1115e+03),
    5: (-2.4191, 1.4969e-01, -1.0876e+01, 1.0509e+02, -6.5672e+02, 2.6222e+03, -6.5918e+03, 1.0016e+04, -8.33e+03, 2.8979e+03),
    6: (-1.9603, -1.0573e+00, 1.3831e+00, -1.0898e+00, 7.4793e-01, -7.632e-01, 7.7348e-01, -4.7805e-01, 1.5327e-01, -1.9787e-02),
    7: (-3.3184, -6.4581e-01, 1.0544e+00, -1.3477e+00, 1.3447e+00, -1.009e+00, 5.316e-01, -1.8112e-01, 3.5502e-02, -3.0381e-03),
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
