"""US9535235B2/example-4: miniature camera lens, 5 elements, 2.96 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 2.96 / 2.2
HALF_FIELD = 37.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.17, None),  # 1: stop
    (1.224, 0.426, (1.544, 55.57)),
    (10.988, 0.051, None),
    (13.353, 0.185, (1.635, 23.97)),
    (2.906, 0.325, None),  # 5
    (0.0, 0.303, (1.535, 56.16)),
    (0.0, 0.301, None),
    (-3.565, 0.399, (1.544, 55.57)),
    (-0.835, 0.025, None),
    (1.805, 0.204, (1.614, 25.58)),  # 10
    (1.056, 0.284, None),
    (-1.9849, 0.202, (1.535, 56.16)),
    (4.4561, 0.1, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.541, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.095, -1.143e-01, 9.929e-02, -9.905e-01, 8.262e-01, 1.047e+00, -3.362e+00),
    3: (0.0, -5.234e-01, 2.175e+00, -7.616e+00, 1.779e+01, -2.477e+01, 1.39e+01),
    4: (0.0, -6.455e-01, 3.65e+00, -1.144e+01, 2.489e+01, -3.299e+01, 1.911e+01),
    5: (-3.824, -1.834e-01, 1.744e+00, -3.747e+00, 6.188e+00, -7.255e+00, 4.199e+00),
    6: (0.0, -4.098e-01, 2.652e-01, -2.188e-01, 1.11e+00, -8.53e-01, 0.0),
    7: (0.0, -4.195e-01, 1.574e-01, -2.245e-01, 4.03e-01, 0.0, 0.0),
    8: (0.0, 1.462e-01, -3.26e-01, 2.316e-02, 2.108e-01, -1.584e-01, 0.0),
    9: (-6.401, -6.621e-02, 1.753e-01, -2.22e-01, 1.355e-01, -4.372e-02, 3.142e-03),
    10: (0.0, -4.092e-01, 9.389e-02, 1.368e-02, -5.921e-03, 1.77e-03, -1.281e-03),
    11: (-13.67, -2.448e-01, 1.141e-01, -3.849e-02, 1.344e-02, -3.254e-03, 2.531e-04),
    12: (0.0, 8.945e-02, -1.733e-02, 1.641e-03, 5.221e-04, 0.0, 0.0),
    13: (0.0, -6.368e-02, 5.938e-03, -1.097e-03, 1.031e-04, 0.0, 0.0),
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
