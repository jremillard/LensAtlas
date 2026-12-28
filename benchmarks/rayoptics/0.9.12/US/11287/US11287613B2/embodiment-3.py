"""US11287613B2/embodiment-3: miniature camera lens, 6 elements, 4.483 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 4.483 / 2.4
HALF_FIELD = 35.465

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.18, None),  # 1: stop
    (1.835, 0.5, (1.5439, 55.95)),
    (2.019, 0.075, None),
    (1.688, 0.578, (1.5439, 55.95)),
    (3.499, 0.26, None),  # 5
    (17.545, 0.487, (1.5439, 55.95)),
    (-3.375, 0.193, None),
    (-1.966, 0.484, (1.6713, 19.24)),
    (-3.953, 0.14, None),
    (-9.363, 1.035, (1.6713, 19.24)),  # 10
    (-4.198, 0.233, None),
    (8.29, 0.717, (1.6397, 23.53)),
    (1.706, 0.3, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.409, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.7948, -5.3083e-02, -2.3877e-02, -5.8935e-03, -3.2925e-02, -1.2953e-02, 5.2858e-02, -4.413e-02, 0.0, 0.0),
    3: (0.0, -1.8211e-01, 6.7909e-02, -8.836e-02, 4.8742e-02, -1.8595e-02, -4.3924e-05, -5.7788e-05, 0.0, 0.0),
    4: (0.0, -1.7227e-01, 4.421e-02, -7.98e-02, 7.0973e-02, -4.1141e-02, -1.1983e-11, 2.802e-11, 0.0, 0.0),
    5: (0.0, -3.7974e-02, 1.6131e-02, -1.2103e-01, 2.6508e-01, -1.6972e-01, 2.1763e-11, -4.5932e-12, 0.0, 0.0),
    6: (0.0, -8.7785e-02, 2.9963e-02, -5.6599e-02, 1.3194e-01, 5.4258e-02, -1.1538e-01, -2.937e-12, 0.0, 0.0),
    7: (3.7296, -9.6845e-02, -2.0615e-01, 7.8681e-01, -1.2634e+00, 1.0801e+00, -3.9111e-01, -2.1838e-11, 0.0, 0.0),
    8: (1.8221, 3.0832e-02, -4.6731e-01, 1.3512e+00, -1.8536e+00, 1.228e+00, -3.34e-01, 2.3881e-11, 0.0, 0.0),
    9: (0.0, 1.9983e-01, -6.7921e-01, 9.8324e-01, -7.4719e-01, 2.2634e-01, 1.3639e-02, -1.4622e-02, 0.0, 0.0),
    10: (0.0, 1.713e-01, -4.9926e-01, 4.0192e-01, 1.6755e-01, -9.0854e-01, 1.2256e+00, -9.1251e-01, 3.6763e-01, -6.1731e-02),
    11: (1.0363, -1.1136e-02, 3.0268e-02, -1.5563e-01, 2.0277e-01, -1.4854e-01, 6.8896e-02, -1.9573e-02, 3.0618e-03, -2.0054e-04),
    12: (6.2937, -2.1766e-01, 8.1951e-02, -9.9886e-03, -4.904e-02, 5.5827e-02, -2.6528e-02, 6.4621e-03, -7.9726e-04, 3.9608e-05),
    13: (-1.4521, -2.208e-01, 1.4e-01, -6.8539e-02, 2.396e-02, -5.7764e-03, 9.3427e-04, -9.653e-05, 5.734e-06, -1.4828e-07),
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
