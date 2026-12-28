"""US9671587B2/example-3: miniature camera lens, 4 elements, 4.19 mm, f/2. RayOptics 0.9.12.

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
EPD = 4.19 / 2
HALF_FIELD = 34.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.341, None),  # 1: stop
    (1.585, 0.669, (1.544, 55.57)),
    (-31.39, 0.024, None),
    (5.71, 0.206, (1.635, 23.91)),
    (1.861, 0.576, None),  # 5
    (0.0, 0.488, (1.535, 56.16)),
    (0.0, 0.371, None),
    (-4.732, 0.454, (1.544, 55.57)),
    (-1.338, 0.446, None),
    (90.0, 0.488, (1.535, 56.16)),  # 10
    (1.502, 0.23, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.743, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.2422, 3.083e-03, -6.044e-03, -7.641e-03, 1.146e-03, 1.951e-02, -1.568e-02),
    3: (0.0, -6.884e-02, 3.406e-01, -6.662e-01, 8.367e-01, -6.098e-01, 1.774e-01),
    4: (0.0, -2.124e-01, 6.075e-01, -9.807e-01, 1.115e+00, -7.857e-01, 2.355e-01),
    5: (-3.606, -8.041e-02, 3.326e-01, -3.716e-01, 3.174e-01, -1.589e-01, 5.025e-02),
    6: (0.0, -1.359e-01, 3.874e-03, -5.565e-02, 4.841e-02, -2.733e-02, 0.0),
    7: (0.0, -9.388e-02, -4.248e-02, -7.408e-03, 3.688e-03, 0.0, 0.0),
    8: (0.0, 6.244e-02, -3.247e-02, -2.286e-02, 9.756e-03, -1.882e-05, 0.0),
    9: (-3.928, -2.158e-02, 4.277e-02, -2.7e-02, 7.239e-03, -5.108e-04, 0.0),
    10: (0.0, -1.297e-01, 2.597e-02, 1.856e-03, -8.888e-04, 6.383e-05, 0.0),
    11: (-7.007, -8.544e-02, 2.733e-02, -7.062e-03, 1.044e-03, -7.548e-05, 1.848e-06),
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
