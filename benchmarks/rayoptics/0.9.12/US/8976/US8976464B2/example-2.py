"""US8976464B2/example-2: miniature camera lens, 4 elements, 2.21 mm, f/2.19. RayOptics 0.9.12.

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
EPD = 2.21 / 2.19
HALF_FIELD = 33.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (1.483, 0.49, (1.5346, 56.16)),
    (-1.8, 0.09, None),
    (-2.471, 0.245, (1.6355, 23.91)),
    (5.0, 0.271, None),  # 5
    (-1.054, 0.46, (1.5346, 56.16)),
    (-0.573, 0.027, None),
    (1.203, 0.363, (1.5346, 56.16)),
    (0.533, 0.25, None),
    (0.0, 0.3, (1.5168, 64.2)),  # 10
    (0.0, 0.594, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -5.632e-02, -2.367e-01, -3.804e-02, -1.922e+00, 2.162e+00, 0.0, 0.0),
    3: (0.0, 6.521e-01, -4.266e+00, 9.279e+00, -7.375e+00, 0.0, 0.0, 0.0),
    4: (0.0, 1.297e+00, -8.803e+00, 2.153e+01, -1.696e+01, -2.775e-01, 0.0, 0.0),
    5: (0.0, 1.217e+00, -6.169e+00, 1.287e+01, -1.302e+01, 6.02e+00, 0.0, 0.0),
    6: (0.0, 1.645e+00, -2.527e+00, 2.231e+00, -2.183e+00, 2.579e+00, 0.0, 0.0),
    7: (-4.387, -4.573e-01, 2.43e+00, -4.456e+00, 4.219e+00, -1.003e+00, -2.34e-01, 0.0),
    8: (0.0, -8.876e-01, 1.222e+00, -1.654e+00, 1.17e+00, -3.217e-01, 0.0, 0.0),
    9: (-5.516, -3.642e-01, 4.722e-01, -5.1e-01, 2.35e-01, 2.483e-02, -6.523e-02, 1.786e-02),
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
