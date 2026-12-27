"""US9958653B2/example-11: wide-angle lens, 14 elements, 12.22 mm, f/1.28. RayOptics 0.9.12.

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
EPD = 12.22 / 1.28
HALF_FIELD = 46.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.643, 1.5, (1.48749, 70.23)),  # 1
    (18.906, 6.89, None),
    (34.644, 1.5, (1.497, 81.61)),
    (14.8, 5.23, None),
    (17.187, 1.5, (1.8061, 40.92)),  # 5
    (11.161, 2.41, None),
    (23.928, 8.36, (2.001, 29.13)),
    (-30.498, 1.0, (1.54814, 45.79)),
    (17.47, 7.52, None),
    (-24.084, 1.2, (1.85478, 24.8)),  # 10
    (20.703, 5.93, (1.72, 43.69)),
    (-37.961, 0.8, None),
    (0.0, 0.4, None),  # 13: stop
    (54.341, 5.44, (1.91082, 35.25)),
    (-30.412, 0.4, None),  # 15
    (39.754, 7.01, (1.497, 81.61)),
    (-19.594, 1.2, (2.001, 29.13)),
    (-38.465, 2.4, None),
    (414.161, 1.0, (1.90366, 31.32)),
    (18.0, 2.3, (1.85478, 24.8)),  # 20
    (25.94, 6.12, None),
    (33.842, 6.35, (1.6935, 53.21)),
    (-18.468, 0.4, None),
    (-276.994, 2.0, (1.8, 29.84)),
    (85.548, 11.94, None),  # 25
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -8.57246e-05, -1.03782e-08, -1.94414e-10),
    6: (-0.692, -7.83164e-05, -1.21507e-07, 1.9634e-10),
    19: (0.0, -1.55962e-05, -6.30133e-09, 2.61539e-10),
    22: (0.0, -5.62796e-06, 9.16059e-09, 8.83497e-11),
    23: (0.0, 4.94331e-05, -6.53931e-08, 4.43411e-10),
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
