"""US11493730B2/example-3: camera lens, 15 elements, 28 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 28 / 1.8
HALF_FIELD = 37.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.059, 1.5, (1.83481, 42.7)),  # 1
    (18.734, 6.57, None),
    (143.57, 3.72, (1.80518, 25.4)),
    (-51.393, 0.1, None),
    (-56.075, 1.35, (1.58913, 61.1)),  # 5
    (65.386, 11.39, None),
    (180.217, 6.16, (1.755, 52.3)),
    (-19.511, 1.2, (1.51742, 52.4)),
    (-162.37, 2.31, None),
    (40.195, 1.2, (1.84666, 23.8)),  # 10
    (19.211, 3.91, (1.51823, 58.9)),
    (53.641, 1.89, None),
    (0.0, 8.26, None),  # 13: stop
    (28.338, 4.96, (1.83481, 42.7)),
    (-100.526, 0.5, None),  # 15
    (-174.847, 2.22, (1.755, 52.3)),
    (-46.525, 0.33, None),
    (-40.822, 1.2, (1.68893, 31.1)),
    (22.046, 4.85, None),
    (42.3, 4.16, (1.84666, 23.8)),  # 20
    (-83.103, 0.1, None),
    (36.525, 1.2, (2.001, 29.1)),
    (21.48, 0.1, None),
    (20.944, 7.54, (1.43875, 94.7)),
    (-42.909, 0.1, None),  # 25
    (-409.522, 1.2, (1.84666, 23.8)),
    (110.006, 4.93, None),
    (-26.949, 1.2, (1.854, 40.4)),
    (-83.777, 15.85, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 8.71643e-06, 4.80876e-09, 5.73527e-11),
    28: (0.0, -1.76678e-05, -1.00929e-08, -7.53781e-11),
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
