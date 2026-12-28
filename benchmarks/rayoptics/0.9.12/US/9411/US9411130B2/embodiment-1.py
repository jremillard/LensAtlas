"""US9411130B2/embodiment-1: miniature camera lens, 6 elements, 7.498 mm, f/1.87. RayOptics 0.9.12.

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
EPD = 7.498 / 1.87
HALF_FIELD = 33.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.667, 1.19, (1.53113, 55.75)),  # 1
    (-80.507, 0.1, None),
    (0.0, 0.132, None),  # 3: stop
    (4.798, 0.59, (1.65055, 21.53)),
    (2.563, 0.555, None),  # 5
    (6.76, 0.79, (1.53113, 55.75)),
    (8.865, 0.359, None),
    (6.961, 0.6, (1.65055, 21.53)),
    (7.026, 0.619, None),
    (75.695, 1.48, (1.53113, 55.75)),  # 10
    (-1.898, 0.389, None),
    (-10.713, 0.58, (1.53113, 55.75)),
    (2.024, 0.617, None),
    (0.0, 0.8, (1.5168, 64.2)),
    (0.0, 0.7, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -6.204e-05, -2.657e-04, 4.307e-05, -8.312e-06, 0.0),
    2: (0.0, -1.251e-04, 8.686e-04, -2.165e-04, 1.357e-05, 0.0),
    4: (0.0, -1.678e-02, 4.453e-03, -6.996e-04, 4.607e-05, 0.0),
    5: (0.0, -2.504e-02, 4.53e-03, -6.508e-04, 3.205e-05, 0.0),
    6: (0.0, -5.398e-03, 4.154e-04, -2.368e-04, 6.189e-05, 0.0),
    7: (0.0, -1.484e-02, 2.35e-03, -5.439e-04, 6.122e-05, 0.0),
    8: (0.0, -2.657e-02, 1.627e-03, 2.532e-04, -3.077e-05, 0.0),
    9: (0.0, -2.144e-02, 1.133e-03, 1.173e-04, -9.377e-06, 0.0),
    10: (0.0, -4.398e-03, 2.695e-04, -3.881e-05, -2.918e-06, 0.0),
    11: (-5.22, -9.87e-03, 2.289e-03, -1.138e-04, -1.438e-06, 0.0),
    12: (0.0175, -1.266e-02, 1.817e-03, -7.123e-05, 3.204e-07, 0.0),
    13: (-8.679, -1.155e-02, 1.286e-03, -1.071e-04, 4.861e-06, -9.3e-08),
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
