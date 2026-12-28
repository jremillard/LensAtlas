"""US9341823B2/example-10: miniature camera lens, 5 elements, 2.76 mm, f/2.41. RayOptics 0.9.12.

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
EPD = 2.76 / 2.41
HALF_FIELD = 39.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.165, None),  # 1: stop
    (0.979, 0.413, (1.544, 55.57)),
    (4.515, 0.047, None),
    (89.131, 0.21, (1.639, 23.25)),
    (5.241, 0.283, None),  # 5
    (-7.535, 0.229, (1.535, 55.66)),
    (-8.543, 0.251, None),
    (-3.233, 0.294, (1.639, 23.25)),
    (-6.318, 0.042, None),
    (1.086, 0.509, (1.535, 55.66)),  # 10
    (0.921, 0.4, None),
    (0.0, 0.175, (1.517, 64.2)),
    (0.0, 0.301, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -5.668e-02, 2.506e-01, -1.677e+00, 3.666e+00, -3.994e+00, -4.355e+00, 0.0),
    3: (0.0, -5.9e-02, -2.017e+00, 1.19e+01, -4.127e+01, 6.008e+01, -2.517e+01, 0.0),
    4: (0.0, 9.466e-02, -1.298e+00, 1.114e+01, -4.131e+01, 6.393e+01, -2.337e+01, 0.0),
    5: (64.91, 1.534e-01, 9.612e-01, -3.229e+00, 1.254e+01, -3.088e+01, 3.811e+01, 0.0),
    6: (0.0, -9.712e-02, -1.139e-01, -9.826e+00, 7.73e+01, -2.544e+02, 3.999e+02, -2.538e+02),
    7: (0.0, 2.123e-01, -2.23e+00, 3.5e+00, 5.491e+00, -2.517e+01, 3.184e+01, -1.412e+01),
    8: (4.746, 1.433e+00, -5.232e+00, 1.07e+01, -1.633e+01, 1.682e+01, -1.031e+01, 2.798e+00),
    9: (4.971, 7.69e-01, -2.033e+00, 2.392e+00, -1.755e+00, 7.871e-01, -1.814e-01, 1.264e-02),
    10: (-5.024, -6.513e-01, 4.468e-01, -1.87e-01, 9.469e-02, -4.499e-02, 1.166e-02, -1.163e-03),
    11: (-4.953, -3.747e-01, 2.907e-01, -2e-01, 1.102e-01, -4.109e-02, 8.269e-03, -6.533e-04),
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
