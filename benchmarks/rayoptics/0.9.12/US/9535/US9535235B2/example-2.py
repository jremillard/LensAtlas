"""US9535235B2/example-2: miniature camera lens, 5 elements, 3.05 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.05 / 2
HALF_FIELD = 36.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.219, None),  # 1: stop
    (1.304, 0.47, (1.544, 55.57)),
    (33.081, 0.055, None),
    (5.178, 0.185, (1.635, 23.97)),
    (1.885, 0.317, None),  # 5
    (0.0, 0.397, (1.535, 56.16)),
    (0.0, 0.268, None),
    (-4.076, 0.399, (1.544, 55.57)),
    (-0.797, 0.05, None),
    (2.54, 0.258, (1.535, 56.16)),  # 10
    (0.888, 0.332, None),
    (-2.171, 0.202, (1.535, 56.16)),
    (-88.093, 0.1, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.492, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.431, -1.016e-01, 8.903e-02, -8.77e-01, 9.986e-01, 9.41e-01, -2.89e+00),
    3: (0.0, -3.916e-01, 2.164e+00, -7.462e+00, 1.754e+01, -2.541e+01, 1.497e+01),
    4: (0.0, -6.684e-01, 3.741e+00, -1.169e+01, 2.431e+01, -3.322e+01, 2.011e+01),
    5: (-14.09, -1.013e-01, 1.666e+00, -4.07e+00, 6.173e+00, -7.179e+00, 4.51e+00),
    6: (0.0, -2.703e-01, 3.019e-01, -3.316e-01, 9.248e-01, -7.408e-01, 0.0),
    7: (0.0, -2.68e-01, 1.447e-01, -2.566e-01, 2.359e-01, 0.0, 0.0),
    8: (0.0, 3.336e-02, -1.512e-01, 1.434e-02, 5.448e-02, -5.099e-02, 0.0),
    9: (-5.272, -2.024e-01, 2.455e-01, -1.758e-01, 1.31e-01, -5.52e-02, 5.401e-03),
    10: (0.0, -3.903e-01, 1.141e-01, 1.663e-02, -1.117e-02, 1.583e-03, -4.543e-04),
    11: (-8.223, -2.001e-01, 1.024e-01, -4.089e-02, 1.211e-02, -2.867e-03, 3.292e-04),
    12: (0.0, 9.784e-02, -1.582e-02, 1.074e-04, 3.785e-04, 0.0, 0.0),
    13: (0.0, -3.858e-02, 6.108e-03, 8.148e-04, -2.85e-04, 0.0, 0.0),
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
