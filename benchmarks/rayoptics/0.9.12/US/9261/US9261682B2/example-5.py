"""US9261682B2/example-5: camera lens, 15 elements, 40.8 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 40.8 / 2.88
HALF_FIELD = 14.775

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (101.0042, 3.0, (2.00069, 25.46)),  # 1
    (70.9827, 7.1, (1.497, 81.54)),
    (-380.7077, 0.15, None),
    (57.857, 6.4, (1.497, 81.54)),
    (430.3072, 1.159, None),  # 5
    (195.2492, 4.6, (2.001, 29.13)),
    (-53.3154, 1.6, (1.70154, 41.24)),
    (25.5454, 2.7, (1.92286, 18.9)),
    (33.9351, 5.37, None),
    (-40.0762, 1.5, (1.8061, 40.92)),  # 10
    (71.8286, 42.677, None),
    (0.0, 1.25, None),  # 12: stop
    (23.9404, 4.94, (1.73077, 40.5)),
    (82.8711, 0.58, None),
    (23.2683, 5.0, (1.497, 81.54)),  # 15
    (152.1455, 1.4, (1.90366, 31.32)),
    (17.4316, 1.22, None),
    (17.2959, 5.35, (1.497, 81.54)),
    (243.7126, 0.15, None),
    (21.5646, 4.0, (1.58313, 59.38)),  # 20
    (-441.2009, 1.743, None),
    (-112.2889, 1.2, (1.72903, 54.04)),
    (17.4561, 4.86, None),
    (49.0253, 1.2, (1.6393, 44.87)),
    (24.3386, 2.608, None),  # 25
    (44.0591, 5.1, (1.762, 40.1)),
    (-55.1131, 31.586, None),
    (0.0, 4.0, (1.51633, 64.14)),
    (0.0, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.4266, -2.9932e-05, -1.1345e-07, -5.3515e-10),
    21: (0.0, 1.5155e-05, -8.0327e-08, 7.3673e-11),
    23: (-1.0346, 1.2152e-05, -2.2375e-08, -1.6219e-11),
    24: (0.0, -3.3317e-07, 0.0, 0.0),
    25: (-0.9997, -2.8738e-06, 0.0, 0.0),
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[26:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
