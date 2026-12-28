"""US12222581B2/example-4: miniature camera lens, 5 elements, 3.71 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.71 / 2
HALF_FIELD = 39.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.36, None),  # 1: stop
    (1.2257, 0.6072, (1.535, 55.69)),
    (5.6229, 0.053, None),
    (11.1241, 0.2, (1.661, 20.37)),
    (3.4255, 0.3305, None),  # 5
    (-24.2005, 0.4, (1.614, 25.59)),
    (-35.3764, 0.431, None),
    (-7.3933, 0.477, (1.535, 55.69)),
    (-1.3509, 0.1968, None),
    (-6.8039, 0.5091, (1.535, 55.69)),  # 10
    (1.4085, 0.2, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.5759, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.644722, 1.998997e-02, 2.038249e-01, -7.225588e-01, 1.604142e+00, -2.034835e+00, 1.381998e+00, -4.515097e-01, 0.0, 0.0),
    3: (-14.73892, -4.81134e-02, -1.137164e+00, 6.461367e+00, -1.687005e+01, 2.391329e+01, -1.792248e+01, 5.547597e+00, 0.0, 0.0),
    4: (33.13859, -8.002167e-02, -8.911405e-01, 6.958445e+00, -1.996043e+01, 3.045276e+01, -2.42522e+01, 8.048227e+00, 0.0, 0.0),
    5: (7.778026, 6.901398e-03, -3.17036e-01, 3.999424e+00, -1.335909e+01, 2.416051e+01, -2.28259e+01, 9.765125e+00, 0.0, 0.0),
    6: (6.421644, -1.757343e-01, -1.624627e-01, 7.313763e-01, -2.079541e+00, 3.41466e+00, -3.286241e+00, 1.456672e+00, 0.0, 0.0),
    7: (-16.28317, -1.454269e-01, 1.278564e-01, -6.571175e-01, 1.655746e+00, -2.22027e+00, 1.561681e+00, -4.325525e-01, 0.0, 0.0),
    8: (-90.0, 5.130491e-02, -2.514247e-01, 1.491593e-01, 2.340949e-01, -5.852905e-01, 5.265645e-01, -2.346963e-01, 5.155298e-02, -4.449901e-03),
    9: (-5.729914, -4.198275e-02, -9.240765e-02, 1.367761e-01, -6.079051e-02, 2.27908e-02, -1.70111e-02, 8.525327e-03, -1.965272e-03, 1.678877e-04),
    10: (1.712568, -2.845923e-01, 9.318556e-02, 1.06505e-01, -9.938734e-02, 3.743269e-02, -7.643764e-03, 8.598517e-04, -4.715256e-05, 8.12714e-07),
    11: (-8.915158, -1.781813e-01, 1.287571e-01, -7.21833e-02, 2.987495e-02, -9.066304e-03, 1.912349e-03, -2.605403e-04, 2.036466e-05, -6.845785e-07),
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
