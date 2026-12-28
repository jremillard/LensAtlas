"""US9541746B2/example-1: camera lens, 10 elements, 49.1 mm, f/1.45. RayOptics 0.9.12.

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
EPD = 49.1 / 1.45
HALF_FIELD = 23.78

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-310.269, 4.18, (1.854, 40.4)),  # 1
    (-54.71, 2.83, None),
    (-51.86, 1.3, (1.85478, 24.8)),
    (-265.838, 1.42, None),
    (57.252, 6.42, (1.7725, 49.6)),  # 5
    (-68.478, 0.51, None),
    (-511.783, 1.1, (1.60311, 60.6)),
    (23.785, 1.99, (1.80809, 22.8)),
    (28.769, 11.24, None),
    (0.0, 0.7, None),  # 10: stop
    (71.034, 5.4, (1.883, 40.8)),
    (-33.098, 1.2, (1.60342, 38)),
    (29.672, 7.62, None),
    (-17.914, 1.5, (1.85478, 24.8)),
    (69.881, 6.87, (1.883, 40.8)),  # 15
    (-32.303, 0.15, None),
    (144.375, 7.62, (1.854, 40.4)),
    (-35.185, 38.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 4.1582e-06, -2.66397e-09, 1.63206e-12, -3.42288e-17),
    6: (0.0, -3.12237e-07, 5.76283e-09, -8.37899e-12, 4.69602e-15),
    18: (0.0, 3.65767e-06, 1.15138e-09, 2.4105e-12, -1.89551e-15),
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
