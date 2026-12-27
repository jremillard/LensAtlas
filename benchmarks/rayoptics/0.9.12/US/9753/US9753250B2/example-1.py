"""US9753250B2/example-1: camera lens, 12 elements, 28.83 mm, f/2.06. RayOptics 0.9.12.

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
EPD = 28.83 / 2.06
HALF_FIELD = 39.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (39.592, 1.5, (1.48749, 70.23)),  # 1
    (15.187, 12.17, None),
    (-18.0, 1.5, (1.72903, 54.04)),
    (-35.265, 0.15, None),
    (70.566, 5.99, (1.741, 52.64)),  # 5
    (-18.593, 0.01, (1.56384, 60.67)),
    (-18.593, 1.5, (1.7552, 27.51)),
    (-31.292, 3.26, None),
    (27086.843, 3.5, (1.59282, 68.63)),
    (-28.799, 1.0, None),  # 10
    (0.0, 4.0, None),  # 11: stop
    (107.028, 1.2, (1.58313, 59.38)),
    (24.102, 8.61, None),
    (54.272, 4.9, (1.59282, 68.63)),
    (-32.908, 0.15, None),  # 15
    (53.73, 5.27, (1.816, 46.62)),
    (-34.121, 0.01, (1.56384, 60.67)),
    (-34.121, 1.5, (1.68893, 31.07)),
    (28.959, 5.78, None),
    (-32.032, 1.5, (1.51633, 64.14)),  # 20
    (-93.059, 13.01, None),
    (0.0, 2.5, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 8.17008e-05, -3.77791e-07, 8.21314e-10),
    4: (0.0, 9.34278e-05, -3.37945e-07, 8.47818e-10),
    12: (0.0, 2.61538e-06, -8.66244e-08, 0.0),
    13: (0.0, 6.26854e-06, -8.16297e-08, 0.0),
    20: (0.0, -1.58883e-05, 0.0, 0.0),
    21: (0.0, 5.00041e-06, 0.0, 0.0),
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
