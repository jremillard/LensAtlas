"""US9354427B2/example-3: miniature camera lens, 6 elements, 3.04 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.04 / 2.2
HALF_FIELD = 37.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.155, None),  # 1: stop
    (1.3713, 0.431, (1.544, 55.57)),
    (-90.0, 0.058, None),
    (14.5069, 0.19, (1.635, 23.91)),
    (1.912, 0.177, None),  # 5
    (1.9527, 0.258, (1.535, 56.16)),
    (3.1512, 0.443, None),
    (-2.0531, 0.47, (1.544, 55.57)),
    (-0.6543, 0.017, None),
    (2.5456, 0.29, (1.535, 56.16)),  # 10
    (0.7499, 0.302, None),
    (-2.7105, 0.195, (1.535, 56.16)),
    (-88.9484, 0.1, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.592, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.5659, -4.803e-02, 4.93e-02, -6.383e-01, 8.364e-01, 9.253e-01, -2.96e+00),
    3: (0.0, -2.772e-01, 1.992e+00, -7.914e+00, 1.78e+01, -2.56e+01, 1.558e+01),
    4: (0.0, -5.245e-01, 3.697e+00, -1.223e+01, 2.417e+01, -3.265e+01, 2.091e+01),
    5: (-21.62, -1.352e-01, 1.603e+00, -4.061e+00, 5.862e+00, -6.945e+00, 4.41e+00),
    6: (0.0, -4.715e-01, 4.522e-01, -6.013e-01, 1.127e+00, -8.323e-01, 0.0),
    7: (0.0, -1.807e-01, -5.912e-03, -2.47e-01, 4.863e-01, 0.0, 0.0),
    8: (0.0, 1.24e-01, -5.705e-03, -4.473e-02, -1.349e-01, 1.001e-01, 0.0),
    9: (-4.486, -2.468e-01, 3.425e-01, -1.684e-01, 9.524e-02, -6.59e-02, 1.428e-02),
    10: (0.0, -3.354e-01, 7.921e-02, 2.146e-02, -1.326e-02, 3.203e-03, -9.607e-04),
    11: (-8.657, -2.095e-01, 1.026e-01, -4.281e-02, 1.4e-02, -3.099e-03, 2.889e-04),
    12: (0.0, 6.702e-02, -1.109e-02, -2.811e-04, 2.589e-04, 0.0, 0.0),
    13: (0.0, -1.832e-02, 2.848e-03, -1.247e-03, 1.156e-04, 0.0, 0.0),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
