"""US9753250B2/example-8: camera lens, 11 elements, 14.72 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 14.72 / 2.04
HALF_FIELD = 39.135

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.057, 1.5, (1.603, 65.44)),  # 1
    (10.899, 7.7, None),
    (79.823, 2.5, (1.92286, 20.88)),
    (-22227.442, 0.01, (1.56384, 60.67)),
    (-22227.442, 1.2, (1.68893, 31.07)),  # 5
    (17.335, 11.08, None),
    (19.55, 5.0, (1.58313, 59.38)),
    (-18.708, 1.5, None),
    (0.0, 3.2, None),  # 9: stop
    (-47.218, 1.1, (1.72916, 54.68)),  # 10
    (26.718, 4.34, None),
    (54.707, 4.0, (1.497, 81.54)),
    (-19.123, 0.4, None),
    (19.365, 5.0, (1.83481, 42.72)),
    (-37.144, 0.01, (1.56384, 60.67)),  # 15
    (-37.144, 1.2, (1.80518, 25.42)),
    (16.773, 2.13, None),
    (84.474, 2.5, (1.4971, 81.56)),
    (-130.934, 13.68, None),
    (0.0, 2.5, (1.51633, 64.14)),  # 20
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -3.64437e-05, -7.01941e-08, 2.60726e-11),
    8: (0.0, 2.33565e-05, -1.07303e-08, 2.66387e-10),
    10: (0.0, 1.72953e-05, 0.0, 0.0),
    11: (0.0, 3.25926e-05, 0.0, 0.0),
    18: (0.0, -5.69194e-05, 3.41816e-07, -6.89837e-10),
    19: (0.0, -7.73276e-06, 4.3479e-07, 4.99868e-11),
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
