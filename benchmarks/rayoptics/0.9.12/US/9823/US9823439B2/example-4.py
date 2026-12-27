"""US9823439B2/example-4: miniature camera lens, 5 elements, 3.996 mm, f/2.06. RayOptics 0.9.12.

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
EPD = 3.996 / 2.06
HALF_FIELD = 38.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.33, None),  # 1: stop
    (1.389, 0.623, (1.5438, 55.57)),
    (4.228, 0.045, None),
    (16.387, 0.21, (1.6499, 21.53)),
    (5.684, 0.443, None),  # 5
    (-29.317, 0.269, (1.5348, 55.66)),
    (-300.0, 0.553, None),
    (30.528, 0.579, (1.5438, 55.57)),
    (-1.833, 0.291, None),
    (-21.203, 0.425, (1.5348, 55.66)),  # 10
    (1.354, 0.3, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.561, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.074, 3.669e-02, 8.608e-02, -2.121e-01, 3.025e-01, -2.132e-01, 1.884e-02, 0.0),
    3: (0.0, -2.176e-01, -4.573e-01, 2.315e+00, -3.884e+00, 3.213e+00, -1.325e+00, 2.033e-01),
    4: (0.0, -2.298e-01, -1.711e-01, 2.579e+00, -5.677e+00, 6.113e+00, -3.259e+00, 6.814e-01),
    5: (-3.597, -2.663e-02, 2.063e-01, 6.038e-01, -1.334e+00, 1.755e-01, 1.845e+00, -1.176e+00),
    6: (0.0, -2.511e-01, -1.408e-01, 4.578e-01, -5.571e-01, -1.836e-01, 8.593e-01, -3.382e-01),
    7: (0.0, -2.448e-01, 1.722e-01, -8.51e-01, 2.154e+00, -2.893e+00, 2.012e+00, -5.385e-01),
    8: (30.37, 1.072e-01, -8.508e-02, -3.766e-02, 6.257e-02, -3.956e-02, 1.239e-02, -1.448e-03),
    9: (-8.406, 1.704e-01, -7.184e-02, -2.608e-02, 2.688e-02, -7.899e-03, 9.167e-04, -2.685e-05),
    10: (0.0, -5.379e-02, -6.595e-02, 7.353e-02, -2.837e-02, 5.391e-03, -5.098e-04, 1.923e-05),
    11: (-6.775, -9.37e-02, 3.061e-02, -8.226e-03, 1.588e-03, -1.78e-04, 8.359e-06, -1.446e-08),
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
