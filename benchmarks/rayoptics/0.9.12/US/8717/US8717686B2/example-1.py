"""US8717686B2/example-1: camera lens, 12 elements, 28.7 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 28.7 / 1.85
HALF_FIELD = 37.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (49.1524, 1.5, (1.7725, 49.61)),  # 1
    (22.6487, 6.3, None),
    (64.7809, 3.5, (1.83481, 42.73)),
    (150.0, 1.7, (1.5168, 63.88)),
    (32.5, 0.1, (1.55389, 38.23)),  # 5
    (28.4668, 15.0, None),
    (41.4076, 4.5, (1.83481, 42.73)),
    (-157.2545, 1.4, (1.51742, 52.32)),
    (39.7009, 11.23, None),
    (31.9258, 5.8146, (1.6968, 55.52)),  # 10
    (-152.5356, 3.9, None),
    (0.0, 0.9989, None),  # 12: stop
    (89.3478, 1.3, (1.51742, 52.2)),
    (39.6652, 5.0, None),
    (-26.3069, 1.4, (1.78472, 25.64)),  # 15
    (50.5684, 3.5, (1.59319, 67.87)),
    (-98.4501, 0.5, None),
    (151.4501, 3.0, (1.7725, 49.62)),
    (-89.8749, 1.1, None),
    (-169.6497, 4.5, (1.804, 46.6)),  # 20
    (-29.454, 38.899672, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.67675e-06, -7.54681e-09, -1.54602e-11, -1.8389e-14),
    19: (0.0, 1.47607e-05, -2.02245e-10, 0.0, 0.0),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
