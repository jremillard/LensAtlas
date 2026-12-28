"""US11402608B2/table-25: camera lens, 12 elements, 83.42 mm, f/1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 83.42 / 1.46
HALF_FIELD = 14.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-147.132, 3.0, (1.6134, 44.3)),  # 1
    (233.555, 0.92, None),
    (113.828, 11.14, (1.43875, 95)),
    (-365.542, 5.7, None),
    (253.825, 4.26, (1.883, 40.8)),  # 5
    (576.783, 0.5, None),
    (135.66, 7.47, (1.43875, 95)),
    (-930.489, 21.0, None),
    (46.11, 7.2, (1.8707, 40.7)),
    (91.063, 0.3, None),  # 10
    (37.527, 11.24, (1.43875, 95)),
    (209.981, 0.93, None),
    (235.883, 2.5, (1.673, 38.3)),
    (22.6, 8.82, None),
    (0.0, 4.85, None),  # 15: stop
    (-41.129, 1.3, (1.673, 38.3)),
    (29.387, 8.51, (1.8919, 37.1)),
    (-76.459, 1.42, None),
    (-49.199, 1.3, (1.738, 32.3)),
    (34.581, 8.04, (1.83481, 42.7)),  # 20
    (-63.74, 0.25, None),
    (210.278, 3.53, (1.6935, 53.2)),
    (-132.75, 38.05, None),
    (0.0, 2.0, (1.51633, 64.1)),
    (0.0, 0.512891, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -1.01e-06, -7.022e-09, 7.043e-12, -5.523e-15, -4.109e-18),
    23: (0.0, 1.762e-06, -6.4e-09, 1.058e-11, -6.034e-15, 0.0),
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
