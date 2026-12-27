"""US9753250B2/example-11: camera lens, 10 elements, 28.55 mm, f/2.07. RayOptics 0.9.12.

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
EPD = 28.55 / 2.07
HALF_FIELD = 39.775

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-71.2, 1.5, (1.618, 63.4)),  # 1
    (19.064, 7.68, None),
    (57.16, 4.11, (1.72, 46.02)),
    (-39.245, 4.53, None),
    (-25.608, 1.02, (1.72151, 29.23)),  # 5
    (-63.382, 1.2, None),
    (33.16, 6.5, (1.497, 81.54)),
    (-21.721, 1.0, None),
    (0.0, 3.5, None),  # 9: stop
    (146.5, 0.8, (1.58313, 59.38)),  # 10
    (23.837, 8.64, None),
    (34.495, 6.0, (1.497, 81.54)),
    (-36.866, 0.5, None),
    (42.624, 6.0, (1.883, 40.76)),
    (-36.668, 0.01, (1.56384, 60.67)),  # 15
    (-36.668, 1.5, (1.6727, 32.1)),
    (24.456, 5.43, None),
    (-49.051, 1.7, (1.8061, 40.92)),
    (-310.884, 13.84, None),
    (0.0, 2.5, (1.51633, 64.14)),  # 20
    (0.0, 1.03, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -1.10828e-05, 4.72533e-09, -5.22571e-11),
    8: (0.0, 1.71078e-05, 0.0, 0.0),
    10: (0.0, -4.69699e-06, 0.0, 0.0),
    11: (0.0, -3.1667e-06, 1.80213e-08, 0.0),
    18: (0.0, -2.66136e-05, 2.09149e-08, -4.32236e-10),
    19: (0.0, 4.54112e-06, 0.0, 0.0),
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
