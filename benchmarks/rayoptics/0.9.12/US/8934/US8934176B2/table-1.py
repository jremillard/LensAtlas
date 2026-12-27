"""US8934176B2/table-1: camera lens, 10 elements, 10.3 mm, f/3.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 10.3 / 3.31
HALF_FIELD = 38.79

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.6779, 1.3, (1.85135, 40.1)),  # 1
    (7.8525, 7.25, None),
    (-94.6821, 1.0, (1.83481, 42.72)),
    (34.1506, 0.31, None),
    (18.6651, 2.51, (1.86074, 23.06)),  # 5
    (78.9142, 23.502, None),
    (18.1125, 1.3, (1.83441, 37.28)),
    (12.2772, 1.76, (1.59319, 67.87)),
    (-2494.0282, 3.9922, None),
    (0.0, 1.0, None),  # 10: stop
    (23.3375, 1.67, (1.744, 44.78)),
    (-19.5626, 1.0, (1.6727, 32.11)),
    (-219.6865, 2.59, None),
    (106.9379, 1.53, (1.80486, 24.73)),
    (28.0039, 1.36, None),  # 15
    (352.0524, 0.83, (1.79952, 42.24)),
    (10.0128, 2.17, (1.6935, 53.2)),
    (-38.1016, 18.729319, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.354, 1.2719e-05, 5.3251e-07, -4.7392e-09, 4.5963e-11),
    7: (-2.0893, 3.0467e-05, 9.8555e-08, -1.0556e-08, 2.2926e-10),
    18: (0.0, 6.6102e-05, 5.9125e-08, 3.8159e-08, -1.1681e-09),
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
