"""US12360339B2/embodiment-1: wide-angle lens, 9 elements, 18.2 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 18.2 / 2.9
HALF_FIELD = 45.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (41.307, 1.2, (1.60311, 60.6)),  # 1
    (9.978, 4.26, None),
    (30.342, 1.0, (1.48749, 70.2)),
    (12.124, 3.17, None),
    (28.492, 2.01, (1.83481, 42.7)),  # 5
    (-662.034, 5.01, None),
    (0.0, 1.8, None),  # 7: stop
    (47.613, 5.77, (1.816, 46.6)),
    (-8.98, 0.91, (1.90366, 31.3)),
    (-16.902, 5.69, None),  # 10
    (-18.534, 0.92, (1.69895, 30.1)),
    (29.517, 4.4, (1.59282, 68.6)),
    (-35.692, 1.1, None),
    (-54.759, 2.1, (1.5311, 55.9)),
    (-34.782, 6.57, None),  # 15
    (-161.374, 4.59, (1.60311, 60.6)),
    (-34.257, 12.94, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, 4.57136e-05, -1.97209e-06, 3.74538e-08, -4.12263e-10, 1.59769e-12),
    15: (0.0, 1.03365e-04, -1.108e-06, 1.95771e-08, -1.88559e-10, 6.52817e-13),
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
