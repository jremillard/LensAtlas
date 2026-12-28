"""US8976464B2/example-5: miniature camera lens, 4 elements, 1.76 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.76 / 2.2
HALF_FIELD = 35.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.035, None),  # 1: stop
    (1.27, 0.384, (1.5346, 56.16)),
    (-1.232, 0.02, None),
    (-5.534, 0.2, (1.6355, 23.91)),
    (1.729, 0.245, None),  # 5
    (-1.137, 0.412, (1.5346, 56.16)),
    (-0.502, 0.02, None),
    (1.341, 0.333, (1.5346, 56.16)),
    (0.455, 0.2, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 10
    (0.0, 0.405, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.4541, -3.084e-01, -7.05e-01, -1.609e+00, -2.963e+01, 0.0, 0.0, 0.0),
    3: (4.591, 7.617e-01, -1.061e+01, 5.039e+01, -1.09e+02, 1.444e+02, 0.0, 0.0),
    4: (17.97, 5.023e-01, -8.662e+00, 7.578e+00, 1.558e+02, -3.645e+02, 0.0, 0.0),
    5: (4.667, 3.349e-01, -2.397e+00, -1.151e+01, 7.875e+01, -1.199e+02, 0.0, 0.0),
    6: (-0.7661, 1.142e+00, -8.712e-01, -3.114e+00, 0.0, 0.0, 0.0, 0.0),
    7: (-0.8945, 1.679e+00, -5.138e+00, 1.819e+01, -3.585e+01, 2.639e+01, 0.0, 0.0),
    8: (1.646, -1.785e+00, 3.772e+00, -8.154e+00, 7.245e+00, 3.028e+00, -1.057e+01, 2.789e+00),
    9: (-4.904, -7.319e-01, 1.488e+00, -2.646e+00, 2.945e+00, -1.926e+00, 6.179e-01, -6.409e-02),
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
