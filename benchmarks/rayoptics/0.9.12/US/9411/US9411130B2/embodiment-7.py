"""US9411130B2/embodiment-7: miniature camera lens, 6 elements, 7.487 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 7.487 / 1.87
HALF_FIELD = 33.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.142, 1.23, (1.53113, 55.75)),  # 1
    (-7.09, 0.1, None),
    (0.0, 0.096, None),  # 3: stop
    (5.075, 0.79, (1.65055, 21.53)),
    (2.422, 0.717, None),  # 5
    (20.211, 0.88, (1.53113, 55.75)),
    (-33.725, 0.15, None),
    (11.091, 0.59, (1.65055, 21.53)),
    (11.078, 0.709, None),
    (-35.467, 1.25, (1.53113, 55.75)),  # 10
    (-1.98, 0.348, None),
    (-8.46, 0.58, (1.53113, 55.75)),
    (2.153, 0.56, None),
    (0.0, 0.8, (1.5168, 64.2)),
    (0.0, 0.7, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.881e-03, -9.539e-04, 7.813e-05, -1.952e-05, 0.0),
    2: (0.0, 1.624e-03, 2.548e-04, -2.875e-04, 2.044e-05, 0.0),
    4: (0.0, -1.179e-02, 5.452e-03, -1.029e-03, 8.013e-05, 0.0),
    5: (0.0, -2.911e-02, 6.343e-03, -1.146e-03, 5.777e-05, 0.0),
    6: (0.0, -1.197e-03, -3.133e-04, 5.696e-05, 4.371e-05, 0.0),
    7: (0.0, -1.278e-02, 6.894e-04, -9.357e-05, 3.253e-05, 0.0),
    8: (0.0, -2.583e-02, 8.841e-04, 5.451e-04, -5.395e-05, 0.0),
    9: (0.0, -2.217e-02, 1.304e-03, 1.998e-04, -8.668e-06, 0.0),
    10: (0.0, -1.085e-02, 8.879e-04, -6.95e-05, 2.989e-06, 0.0),
    11: (-5.707, -1.022e-02, 2.995e-03, -2.205e-04, 4.113e-06, 0.0),
    12: (1.89, -9.593e-03, 1.895e-03, -1.026e-04, 1.916e-06, 0.0),
    13: (-9.819, -1.151e-02, 1.127e-03, -8.205e-05, 3.042e-06, -4.73e-08),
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
