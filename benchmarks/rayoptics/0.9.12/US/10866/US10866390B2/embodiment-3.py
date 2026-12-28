"""US10866390B2/embodiment-3: camera lens, 13 elements, 87 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 87 / 1.24
HALF_FIELD = 13.96

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (123.907, 5.8, (1.6968, 55.5)),  # 1
    (282.514, 0.5, None),
    (46.588, 13.03, (1.497, 81.5)),
    (142.77, 0.5, None),
    (42.0, 14.0, (1.497, 81.5)),  # 5
    (592.891, 0.5, None),
    (201.583, 2.5, (1.66565, 35.6)),
    (28.485, 13.54, None),
    (0.0, 9.33, None),  # 9: stop
    (-44.951, 1.6, (1.66565, 35.6)),  # 10
    (38.698, 1.0, (1.60401, 24.2)),
    (50.034, 8.54, (1.95375, 32.3)),
    (-55.045, 1.79, None),
    (-42.891, 1.6, (1.6398, 34.5)),
    (35.224, 8.16, (1.804, 46.6)),  # 15
    (-112.457, 1.5, None),
    (111.302, 9.19, (1.816, 46.6)),
    (-44.595, 2.0, (1.6727, 32.1)),
    (117.419, 4.92, None),
    (-80.743, 2.0, (1.58313, 59.4)),  # 20
    (79.203, 0.85, None),
    (63.004, 6.44, (1.883, 40.8)),
    (-391.644, 13.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.09691e-07, -4.75026e-11, 1.80169e-14, -1.39805e-17, 0.0),
    16: (0.0, 2.05426e-06, -3.50634e-09, 2.50733e-11, -7.38892e-14, 8.38707e-17),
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
