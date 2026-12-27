"""US10191253B2/example-2: camera lens, 12 elements, 17.27 mm, f/1.29. RayOptics 0.9.12.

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
EPD = 17.27 / 1.29
HALF_FIELD = 36.47

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (60.0, 1.5, (1.51633, 64.14)),  # 1
    (15.321, 7.79, None),
    (51.957, 4.18, (2.00069, 25.46)),
    (-40.711, 1.67, (1.58144, 40.75)),
    (18.522, 6.11, None),  # 5
    (-15.466, 2.14, (1.80518, 25.42)),
    (40.917, 5.53, (1.72916, 54.68)),
    (-29.285, 0.4, None),
    (477.426, 3.4, (2.001, 29.13)),
    (-41.268, 0.4, None),  # 10
    (76.38, 3.61, (1.72916, 54.68)),
    (-64.022, 0.6, None),
    (0.0, 0.6, None),  # 13: stop
    (25.427, 2.74, (1.43875, 94.93)),
    (49.067, 4.29, None),  # 15
    (100.636, 1.2, (1.88202, 37.22)),
    (20.772, 7.85, None),
    (52.118, 6.63, (1.43875, 94.93)),
    (-25.082, 0.4, None),
    (35.5, 5.63, (1.43875, 94.93)),  # 20
    (-35.582, 4.29, None),
    (-25.262, 1.5, (1.84666, 23.78)),
    (-38.219, 11.33, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -6.25493e-06, 3.64926e-09, 2.64667e-11),
    2: (-0.044, -3.93649e-06, -2.5751e-08, -7.47822e-11),
    16: (0.0, -3.64663e-05, 7.1628e-08, -1.39163e-10),
    17: (0.0, -2.996e-05, 3.10159e-08, -1.2213e-10),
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
