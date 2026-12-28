"""US10718930B2/embodiment-2: wide-angle lens, 13 elements, 18.52 mm, f/1.31. RayOptics 0.9.12.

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
EPD = 18.52 / 1.31
HALF_FIELD = 49.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (243.506, 2.32, (1.61881, 63.9)),  # 1
    (23.259, 18.73, None),
    (-71.369, 1.88, (1.804, 46.6)),
    (53.25, 1.83, None),
    (96.579, 1.55, (1.89286, 20.4)),  # 5
    (31.82, 9.12, (1.6727, 32.1)),
    (-358.338, 0.38, None),
    (41.332, 8.62, (2.001, 29.1)),
    (-101.071, 4.6, None),
    (94.263, 4.99, (1.95375, 32.3)),  # 10
    (-53.514, 1.5, (1.5927, 35.3)),
    (21.145, 5.85, None),
    (-97.33, 1.3, (1.816, 46.6)),
    (78.765, 0.2, None),
    (30.613, 8.93, (1.53775, 74.7)),  # 15
    (-39.236, 1.77, None),
    (0.0, 6.47, None),  # 17: stop
    (-26.049, 7.55, (1.53775, 74.7)),
    (-15.799, 1.28, (2.0033, 28.3)),
    (-53.733, 0.24, None),  # 20
    (87.041, 11.11, (1.55032, 75.5)),
    (-29.957, 0.19, None),
    (-261.673, 6.56, (1.8208, 42.7)),
    (-36.349, 38.97, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (-288.243, 2.53918e-04, -5.60715e-05, 1.05587e-05, -1.30023e-06, 1.13235e-07, -6.65573e-09, 2.44328e-10, -4.42776e-12, -2.15463e-14, 2.49515e-15, -2.05118e-17, -9.49586e-19, 2.35592e-20, -1.63526e-22),
    2: (0.0, -5.25304e-07, 1.58036e-05, -4.51676e-06, 3.83224e-07, -1.429e-08, 1.79558e-10, 0.0, 9.10642e-14, 0.0, -1.62442e-16, 0.0, 5.014e-20, 0.0, 0.0),
    8: (-4.65362, -3.58049e-05, 1.58079e-05, -3.49377e-06, 5.95434e-07, -6.64222e-08, 3.9689e-09, -3.41335e-11, -8.41371e-12, 2.7568e-14, 4.44778e-14, -1.95609e-15, -1.8048e-17, 2.79012e-18, -4.79825e-20),
    23: (0.0, 0.0, -9.57123e-06, 0.0, -1.56569e-09, 0.0, -2.48776e-12, 0.0, -8.81513e-15, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
