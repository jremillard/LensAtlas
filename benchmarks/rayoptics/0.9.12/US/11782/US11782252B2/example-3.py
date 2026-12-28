"""US11782252B2/example-3: camera lens, 13 elements, 24.652 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 24.652 / 1.85
HALF_FIELD = 41.267

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (43.294, 2.0, (1.98612, 16.5)),  # 1
    (20.659, 8.62, None),
    (124.059, 2.3, (1.58313, 59.4)),
    (34.294, 9.42, None),
    (37.686, 4.6, (2.00272, 19.3)),  # 5
    (3213.278, 7.95, None),
    (-35.25, 1.1, (1.65412, 39.7)),
    (41.565, 1.8, None),
    (38.751, 5.12, (1.95375, 32.3)),
    (-54.359, 1.0, None),  # 10
    (0.0, 1.5, None),  # 11: stop
    (40.904, 6.76, (1.618, 63.3)),
    (-20.902, 1.0, (1.8081, 22.8)),
    (120.048, 2.87, None),
    (-27.052, 0.85, (1.53172, 48.8)),  # 15
    (15.508, 6.84, (1.497, 81.5)),
    (-71.726, 0.5, None),
    (28.109, 6.51, (1.72916, 54.7)),
    (-53.978, 5.32, None),
    (-98.87, 1.2, (1.75211, 25)),  # 20
    (221.536, 3.45, None),
    (-149.243, 1.7, (1.88202, 37.2)),
    (84.715, 0.2, None),
    (34.379, 5.14, (1.497, 81.5)),
    (147.518, 13.05, None),  # 25
    (0.0, 1.0, (1.51633, 64.1)),
    (0.0, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.25856e-06, -1.67012e-08, 0.0, 0.0),
    4: (0.0, -1.0245e-05, -3.0779e-08, -2.75699e-11, 5.8953e-14),
    22: (0.0, -1.0948e-04, 4.43415e-07, -9.60874e-10, 0.0),
    23: (0.0, -6.3805e-05, 5.14863e-07, -9.66883e-10, 0.0),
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[24:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
