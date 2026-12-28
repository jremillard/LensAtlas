"""US12669702B2/example-2: camera lens, 15 elements, 34.09 mm, f/1.45. RayOptics 0.9.12.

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
EPD = 34.09 / 1.45
HALF_FIELD = 32.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (88.572, 2.0, (1.58313, 59.4)),  # 1
    (34.245, 9.15, None),
    (-30.59, 1.2, (1.56732, 42.8)),
    (53.915, 2.3, None),
    (62.944, 11.42, (1.83481, 42.7)),  # 5
    (-23.941, 1.4, (1.85478, 24.8)),
    (-47.25, 3.03, None),
    (57.044, 4.07, (1.92286, 20.9)),
    (-2074.345, 0.99, None),
    (30.498, 3.7, (1.59522, 67.7)),  # 10
    (58.291, 1.2, (1.85478, 24.8)),
    (27.083, 5.61, None),
    (0.0, 10.38, None),  # 13: stop
    (-27.657, 5.45, (1.43875, 94.7)),
    (-15.312, 1.0, (1.77047, 29.7)),  # 15
    (-76.877, 0.15, None),
    (78.338, 10.14, (1.497, 81.5)),
    (-26.67, 0.15, None),
    (-351.94, 4.9, (1.804, 46.5)),
    (-39.592, 1.0, None),  # 20
    (65.421, 7.46, (2.001, 29.1)),
    (-63.24, 1.2, (1.738, 32.3)),
    (35.661, 6.94, None),
    (-52.972, 1.0, (1.6134, 44.3)),
    (110.397, 0.2, None),  # 25
    (59.973, 4.12, (1.59522, 67.7)),
    (1144.661, 13.67, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 2.12964e-06, -1.52028e-09, 1.93728e-11, 0.0),
    19: (0.0, -8.83374e-06, -2.00315e-09, -1.99539e-12, -1.41539e-14),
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
