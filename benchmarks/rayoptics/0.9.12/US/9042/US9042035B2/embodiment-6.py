"""US9042035B2/embodiment-6: miniature camera lens, 5 elements, 7.498 mm, f/1.87. RayOptics 0.9.12.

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
HALF_FIELD = 33.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.171, 1.56, (1.53113, 55.75)),  # 1
    (-21.305, 0.0, None),
    (0.0, 0.452, None),  # 3: stop
    (-5.92, 0.6, (1.65055, 21.53)),
    (-600.0, 0.587, None),  # 5
    (3.176, 0.83, (1.53113, 55.75)),
    (4.693, 0.8, None),
    (-29.682, 1.48, (1.53113, 55.75)),
    (-2.188, 0.777, None),
    (-2.362, 0.6, (1.53113, 55.75)),  # 10
    (7.787, 0.313, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.375e-03, -6.011e-04, 1.447e-04, -4.706e-05, 0.0),
    2: (0.0, -2.173e-03, -5.832e-04, -4.442e-04, 5.117e-05, 0.0),
    4: (0.0, 7.991e-03, -9.641e-04, -6.472e-04, 1.141e-04, 0.0),
    5: (0.0, -2.81e-03, 2.123e-03, -6.564e-04, 6.648e-05, 0.0),
    6: (0.0, -1.865e-02, 9.913e-04, -1.235e-04, -1.869e-08, 0.0),
    7: (0.0, -3.072e-03, -2.242e-03, 2.795e-04, -2.85e-05, 0.0),
    8: (0.0, 4.275e-04, 3.206e-04, -1.842e-04, -1.07e-05, 0.0),
    9: (-4.789, -1.432e-02, 4.78e-03, -7.789e-04, 4.104e-05, 0.0),
    10: (-6.21, -1.045e-02, 6.585e-04, -2.012e-04, 2.408e-06, 0.0),
    11: (0.6878, -1.158e-02, 8.186e-04, -8.38e-05, 3.277e-06, -4.327e-08),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
