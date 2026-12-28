"""US9354427B2/example-2: miniature camera lens, 6 elements, 3.04 mm, f/2.2. RayOptics 0.9.12.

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
    (1.3712, 0.423, (1.544, 55.57)),
    (49.1997, 0.06, None),
    (11.0752, 0.19, (1.635, 23.91)),
    (1.8771, 0.173, None),  # 5
    (1.8465, 0.259, (1.535, 56.16)),
    (3.0454, 0.467, None),
    (-2.0561, 0.456, (1.544, 55.57)),
    (-0.6508, 0.015, None),
    (2.5948, 0.294, (1.535, 56.16)),  # 10
    (0.7385, 0.3, None),
    (-2.8905, 0.195, (1.535, 56.16)),
    (-90.0, 0.1, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.591, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.5571, -4.837e-02, 4.875e-02, -6.311e-01, 8.322e-01, 9.253e-01, -2.96e+00),
    3: (0.0, -2.804e-01, 1.987e+00, -7.92e+00, 1.78e+01, -2.56e+01, 1.558e+01),
    4: (0.0, -5.243e-01, 3.689e+00, -1.225e+01, 2.42e+01, -3.265e+01, 2.091e+01),
    5: (-20.84, -1.318e-01, 1.604e+00, -4.081e+00, 5.876e+00, -6.945e+00, 4.41e+00),
    6: (0.0, -4.676e-01, 4.493e-01, -6.092e-01, 1.121e+00, -8.324e-01, 0.0),
    7: (0.0, -1.808e-01, -8.288e-03, -2.339e-01, 4.838e-01, 0.0, 0.0),
    8: (0.0, 1.167e-01, 7.914e-05, -4.749e-02, -1.382e-01, 1.045e-01, 0.0),
    9: (-4.522, -2.441e-01, 3.403e-01, -1.683e-01, 9.569e-02, -6.569e-02, 1.404e-02),
    10: (0.0, -3.291e-01, 7.882e-02, 2.119e-02, -1.331e-02, 3.003e-03, -8.969e-04),
    11: (-8.535, -2.069e-01, 1.02e-01, -4.357e-02, 1.414e-02, -3.037e-03, 2.777e-04),
    12: (0.0, 5.831e-02, -8.707e-03, -4.684e-04, 2.17e-04, 0.0, 0.0),
    13: (0.0, -1.76e-02, 2.74e-03, -9.983e-04, 5.743e-05, 0.0, 0.0),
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
