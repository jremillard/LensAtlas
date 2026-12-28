"""US12164085B2/table-13: miniature camera lens, 5 elements, 3.454 mm, f/2.23. RayOptics 0.9.12.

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
EPD = 3.454 / 2.23
HALF_FIELD = 39.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.174, None),  # 1: stop
    (1.353, 0.58, (1.5444, 55.82)),
    (6.085, 0.05, None),
    (15.238, 0.231, (1.661, 20.53)),
    (4.148, 0.374, None),  # 5
    (850693.831, 0.416, (1.5444, 55.82)),
    (4637197.092, 0.414, None),
    (8.08, 0.49, (1.5444, 55.82)),
    (-1.854, 0.324, None),
    (-7.85, 0.381, (1.5346, 55.69)),  # 10
    (1.247, 0.396, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.252, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.12956, -4.4578e-02, 4.0621e-01, -3.6791e+00, 2.0331e+01, -7.1432e+01, 1.5685e+02, -2.0916e+02, 1.55e+02, -4.9121e+01),
    3: (-30.169, -2.9762e-01, 4.2915e-01, -1.5492e+00, 1.6288e+01, -8.427e+01, 2.3352e+02, -3.6946e+02, 3.1508e+02, -1.1264e+02),
    4: (-212.91, -2.8233e-01, 5.4532e-01, 2.3136e-01, 4.0341e+00, -3.8148e+01, 1.2512e+02, -2.1307e+02, 1.8898e+02, -6.9157e+01),
    5: (-78.586, 4.8414e-02, 7.9215e-01, -6.4169e+00, 4.8329e+01, -2.22e+02, 6.1478e+02, -1.0096e+03, 9.0713e+02, -3.4392e+02),
    6: (489.93, -2.712e-01, 2.9401e-01, -3.1153e+00, 2.1775e+01, -8.7207e+01, 2.0625e+02, -2.8962e+02, 2.2499e+02, -7.4857e+01),
    7: (-676.14, -2.2086e-01, -4.8983e-02, -1.1109e-01, 1.1815e+00, -3.59e+00, 5.7063e+00, -5.1325e+00, 2.4978e+00, -5.0872e-01),
    8: (14.716, 1.7317e-01, -6.2424e-01, 1.3475e+00, -2.1221e+00, 2.178e+00, -1.4594e+00, 6.076e-01, -1.4001e-01, 1.3495e-02),
    9: (-0.036575, 4.4377e-01, -8.4349e-01, 1.332e+00, -1.3388e+00, 8.3875e-01, -3.298e-01, 7.9532e-02, -1.0772e-02, 6.2856e-04),
    10: (13.131, -1.8581e-01, -2.8397e-01, 6.708e-01, -5.4246e-01, 2.4214e-01, -6.5632e-02, 1.0814e-02, -1.0012e-03, 4.0126e-05),
    11: (-6.8661, -1.8394e-01, 7.4693e-02, 1.6876e-02, -3.4688e-02, 1.7981e-02, -5.0728e-03, 8.3669e-04, -7.5615e-05, 2.8924e-06),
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
