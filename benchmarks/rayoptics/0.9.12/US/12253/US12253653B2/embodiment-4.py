"""US12253653B2/embodiment-4: wide-angle lens, 4 elements, 2.092 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 2.092 / 2.2
HALF_FIELD = 47.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.8, None),  # 1: stop
    (2.19, 0.545, (1.67, 19.39)),
    (1.357, 0.237, None),
    (3.526, 1.451, (1.5444, 55.82)),
    (2.913, 0.032, None),  # 5
    (1.365, 1.051, (1.5444, 55.82)),
    (-0.947, 0.037, None),
    (2.066, 0.53, (1.67, 19.39)),
    (0.744, 0.443, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 10
    (0.0, 0.449, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-25.685, 3.6343e-01, 4.158e-01, -6.311e+00, 3.1086e+01, -8.6915e+01, 1.4855e+02, -1.5305e+02, 8.7331e+01, -2.121e+01),
    3: (-11.296, 1.1169e+00, -3.5058e+00, 5.6242e+01, -6.9683e+02, 5.5758e+03, -2.7397e+04, 8.0326e+04, -1.2803e+05, 8.443e+04),
    4: (-13.423, 2.7579e-01, -5.5162e+00, 1.4157e+02, -2.0989e+03, 1.9312e+04, -1.1063e+05, 3.8138e+05, -7.2075e+05, 5.7127e+05),
    5: (-83.68, 3.9166e-01, -5.0118e+00, 1.7068e+01, -3.7231e+01, 5.4712e+01, -5.368e+01, 3.3828e+01, -1.2447e+01, 2.0526e+00),
    6: (-1.7761, 3.0533e-01, -3.0198e+00, 9.6949e+00, -1.9405e+01, 2.5184e+01, -2.1123e+01, 1.104e+01, -3.2663e+00, 4.1694e-01),
    7: (-3.945, 4.7389e-01, -1.5582e+00, 3.5672e+00, -6.1209e+00, 6.9827e+00, -5.0569e+00, 2.2337e+00, -5.4894e-01, 5.7526e-02),
    8: (-0.8541, 4.8276e-02, -1.2308e+00, 1.9858e+00, -2.4341e+00, 2.3379e+00, -1.5071e+00, 5.8754e-01, -1.2389e-01, 1.0806e-02),
    9: (-4.0634, -1.0805e-01, -2.2239e-01, 4.1752e-01, -3.6331e-01, 1.8958e-01, -6.1798e-02, 1.2318e-02, -1.3761e-03, 6.6241e-05),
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
