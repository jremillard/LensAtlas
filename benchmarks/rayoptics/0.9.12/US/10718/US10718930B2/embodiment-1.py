"""US10718930B2/embodiment-1: wide-angle lens, 13 elements, 20.5 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 20.5 / 1.45
HALF_FIELD = 46.54

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (280.047, 2.32, (1.60311, 60.6)),  # 1
    (24.883, 17.51, None),
    (-99.771, 1.88, (1.788, 47.4)),
    (47.733, 1.09, None),
    (52.034, 1.55, (1.89286, 20.4)),  # 5
    (25.001, 10.58, (1.74, 28.3)),
    (116.448, 0.23, None),
    (38.596, 9.98, (1.9165, 31.6)),
    (-92.636, 4.6, None),
    (58.094, 5.8, (1.85026, 32.3)),  # 10
    (-46.62, 1.49, (1.60342, 38)),
    (19.625, 5.08, None),
    (-76.613, 1.3, (1.65412, 39.7)),
    (76.613, 0.2, None),
    (26.45, 6.53, (1.497, 81.5)),  # 15
    (-60.404, 2.22, None),
    (0.0, 7.32, None),  # 17: stop
    (-19.091, 3.99, (1.48749, 70.2)),
    (-15.527, 1.65, (1.84666, 23.8)),
    (-44.569, 0.2, None),  # 20
    (100.123, 8.3, (1.618, 63.4)),
    (-28.402, 0.19, None),
    (-116.747, 6.01, (1.854, 40.4)),
    (-33.943, 38.32, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 7.67939e-05, -2.49717e-05, 8.06146e-06, -1.20624e-06, 1.12499e-07, -6.71315e-09, 2.432e-10, -4.17725e-12, -2.99427e-14, 2.55967e-15, -1.91367e-17, -9.63712e-19, 2.34031e-20, -1.63231e-22),
    8: (-2.548, -1.50859e-05, 6.88677e-06, -2.56182e-06, 5.14663e-07, -6.24564e-08, 3.92487e-09, -3.11678e-11, -9.30826e-12, 8.49317e-14, 4.26623e-14, -1.87343e-15, -2.18804e-17, 2.848e-18, -4.76121e-20),
    23: (0.0, 0.0, -1.19705e-05, 0.0, -2.93407e-09, 0.0, -6.98369e-12, 0.0, -1.35994e-14, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
