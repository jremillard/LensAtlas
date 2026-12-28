"""US9235025B2/example-1: camera lens, 10 elements, 49.53 mm, f/1.45. RayOptics 0.9.12.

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
EPD = 49.53 / 1.45
HALF_FIELD = 23.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (61.471, 5.22, (1.854, 40.4)),  # 1
    (-169.176, 1.55, None),
    (-78.868, 1.3, (1.80809, 22.8)),
    (131.78, 0.2, None),
    (85.204, 4.9, (1.883, 40.8)),  # 5
    (-88.169, 0.48, None),
    (294.021, 3.04, (1.80809, 22.8)),
    (-69.834, 1.6, (1.7725, 49.6)),
    (32.32, 11.19, None),
    (0.0, 0.7, None),  # 10: stop
    (51.567, 5.49, (1.804, 46.6)),
    (-30.6, 1.2, (1.65412, 39.7)),
    (30.799, 7.37, None),
    (-16.352, 1.5, (1.85478, 24.8)),
    (70.692, 7.43, (1.883, 40.8)),  # 15
    (-28.636, 0.15, None),
    (153.506, 8.05, (1.854, 40.4)),
    (-33.829, 38.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 1.89259e-06, -7.63221e-10, -2.2325e-13, 2.49921e-15, 0.0),
    9: (0.0, 8.69296e-07, 1.56418e-08, -1.51039e-10, 7.43393e-13, -1.49889e-15),
    18: (0.0, 4.17822e-06, 2.03663e-09, 1.86499e-13, 8.53744e-16, 0.0),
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
