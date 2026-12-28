"""US9678313B2/example-4: miniature camera lens, 6 elements, 3.03 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.03 / 2
HALF_FIELD = 37.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.208, None),  # 1: stop
    (1.3099, 0.444, (1.544, 55.57)),
    (9.4262, 0.084, None),
    (5.696, 0.185, (1.635, 23.91)),
    (1.6352, 0.161, None),  # 5
    (2.2921, 0.324, (1.535, 56.16)),
    (-90.0, 0.368, None),
    (-1.4058, 0.493, (1.544, 55.57)),
    (-0.7785, 0.015, None),
    (3.1233, 0.364, (1.535, 56.16)),  # 10
    (1.2069, 0.282, None),
    (-1.9909, 0.202, (1.535, 56.16)),
    (-90.0, 0.1, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.499, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.449, -1.184e-01, 1.481e-01, -9.474e-01, 9.585e-01, 9.423e-01, -2.839e+00),
    3: (0.0, -3.19e-01, 2.059e+00, -7.415e+00, 1.734e+01, -2.544e+01, 1.524e+01),
    4: (0.0, -6.755e-01, 3.825e+00, -1.175e+01, 2.402e+01, -3.313e+01, 2.035e+01),
    5: (-16.87, -1.772e-01, 1.703e+00, -3.927e+00, 5.926e+00, -7.209e+00, 4.51e+00),
    6: (0.0, -3.241e-01, 4.171e-01, -6.59e-01, 1.271e+00, -8.058e-01, 0.0),
    7: (0.0, -8.044e-02, 2.924e-02, -3.955e-01, 5.636e-01, 0.0, 0.0),
    8: (0.0, 1.995e-01, -1.69e-01, 1.705e-01, -1.021e-01, 1.693e-03, 0.0),
    9: (-4.031, -2.473e-01, 3.123e-01, -1.793e-01, 1.159e-01, -5.39e-02, 5.944e-03),
    10: (0.0, -3.32e-01, 7.333e-02, -1.069e-02, -1.693e-02, 3.76e-03, 3.89e-03),
    11: (-13.51, -1.637e-01, 8.341e-02, -3.566e-02, 1.2e-02, -3.468e-03, 4.64e-04),
    12: (0.0, 1.394e-01, -3.01e-02, -7.976e-04, 1.262e-03, 0.0, 0.0),
    13: (0.0, -8.075e-03, -9.692e-03, 8.946e-04, 1.651e-04, 0.0, 0.0),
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
