"""US9195031B2/example-8: miniature camera lens, 5 elements, 3.41 mm, f/2.24. RayOptics 0.9.12.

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
EPD = 3.41 / 2.24
HALF_FIELD = 39.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.165, None),  # 1: stop
    (1.524, 0.508, (1.544, 55.57)),
    (38.148, 0.056, None),
    (17.629, 0.229, (1.635, 23.97)),
    (2.156, 0.216, None),  # 5
    (2.216, 0.309, (1.544, 55.57)),
    (3.859, 0.49, None),
    (-2.974, 0.553, (1.544, 55.57)),
    (-0.813, 0.206, None),
    (-20.439, 0.378, (1.535, 56.16)),  # 10
    (0.973, 0.25, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.773, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.2244, -1.043e-02, -4.942e-02, 1.339e-02, -1.003e-01, 3.042e-01, -4.1e-01),
    3: (0.0, -2.143e-01, 1.012e+00, -2.884e+00, 4.539e+00, -4.551e+00, 1.966e+00),
    4: (0.0, -3.155e-01, 1.639e+00, -4.118e+00, 6.281e+00, -6.306e+00, 2.948e+00),
    5: (-10.97, -1.066e-01, 8.038e-01, -1.366e+00, 1.539e+00, -1.367e+00, 6.429e-01),
    6: (0.0, -2.504e-01, 1.299e-01, -9.426e-02, 1.765e-01, -1.021e-01, 0.0),
    7: (0.0, -1.028e-01, -1.514e-02, -7.072e-02, 8.306e-02, 0.0, 0.0),
    8: (0.0, -1.293e-02, 6.409e-02, -3.081e-02, -4.417e-02, 2.357e-02, 0.0),
    9: (-3.523, -1.407e-01, 1.22e-01, -3.18e-02, 2.362e-02, -1.486e-02, 2.515e-03),
    10: (0.0, -1.208e-01, 3.208e-02, 6.007e-03, -3.603e-03, 5.28e-04, -2.564e-05),
    11: (-7.318, -1.106e-01, 4.74e-02, -1.614e-02, 3.435e-03, -4.287e-04, 2.416e-05),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
