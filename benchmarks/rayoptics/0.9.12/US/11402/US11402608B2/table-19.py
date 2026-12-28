"""US11402608B2/table-19: camera lens, 12 elements, 83.42 mm, f/1.46. RayOptics 0.9.12.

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
HALF_FIELD = 14.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2771.91, 3.0, (1.6134, 44.3)),  # 1
    (77.55, 1.06, None),
    (71.072, 11.59, (1.43875, 95)),
    (233.833, 1.7, None),
    (169.341, 5.96, (1.83481, 42.7)),  # 5
    (504.067, 1.56, None),
    (75.757, 7.72, (1.43875, 95)),
    (208.698, 21.29, None),
    (45.357, 7.07, (1.883, 40.8)),
    (91.22, 1.57, None),  # 10
    (36.235, 9.13, (1.43875, 95)),
    (182.643, 0.8, None),
    (189.667, 2.5, (1.673, 38.3)),
    (22.507, 8.89, None),
    (0.0, 4.9, None),  # 15: stop
    (-40.735, 1.3, (1.673, 38.3)),
    (27.931, 11.61, (1.90043, 37.4)),
    (-67.789, 1.3, None),
    (-47.419, 1.3, (1.738, 32.3)),
    (32.679, 8.18, (1.83481, 42.7)),  # 20
    (-66.97, 0.25, None),
    (190.114, 3.25, (1.7725, 49.5)),
    (-202.19, 37.97, None),
    (0.0, 2.0, (1.51633, 64.1)),
    (0.0, 0.503858, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -2.51e-06, -1.181e-08, 1.073e-12, -2.199e-14, -2.692e-17),
    23: (0.0, 2.395e-07, -1.141e-08, 9.221e-12, -3.61e-14, 0.0),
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
