"""US10634875B2/example-5: miniature camera lens, 6 elements, 3.96 mm, f/1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.96 / 1.94
HALF_FIELD = 40.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.3605, None),  # 1: stop
    (1.4822, 0.6003, (1.5443, 55.86)),
    (6.9654, 0.0739, None),
    (14.517, 0.22, (1.6503, 21.54)),
    (3.6454, 0.3253, None),  # 5
    (16.7617, 0.37, (1.5348, 55.66)),
    (-40.1055, 0.5066, None),
    (-2.6789, 0.4338, (1.5443, 55.86)),
    (-1.1335, 0.0647, None),
    (5.7982, 0.49, (1.5348, 55.66)),  # 10
    (1.2715, 0.3204, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.7249, None),
    (-5.0688, 0.34, (1.5348, 55.66)),
    (0.0, 0.02, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.7258868, 2.010536e-02, 4.598823e-02, -8.765802e-02, 1.029925e-01, -7.285853e-02, 3.432288e-02, -1.980244e-02),
    3: (0.0, -1.083129e-01, 1.956202e-01, -3.702047e-01, 6.912813e-01, -9.606793e-01, 6.925155e-01, -1.99764e-01),
    4: (0.0, -1.216047e-01, 3.811572e-01, -5.713462e-01, 7.915984e-01, -9.246998e-01, 6.783978e-01, -2.033564e-01),
    5: (13.83915, -8.231056e-02, 4.783715e-01, -1.55073e+00, 3.975351e+00, -6.466159e+00, 5.702728e+00, -2.05549e+00),
    6: (60.30071, -1.266753e-01, -7.291678e-02, 8.635787e-01, -3.701416e+00, 7.216027e+00, -6.925473e+00, 2.650943e+00),
    7: (0.0, -1.041428e-01, 5.181238e-02, -1.367315e-01, -4.266249e-02, 3.43847e-01, -3.941735e-01, 1.546324e-01),
    8: (0.0, -8.73339e-03, 1.348496e-01, -4.06e-01, 5.347362e-01, -3.994293e-01, 1.538365e-01, -2.293918e-02),
    9: (-4.983428, -1.196548e-01, 1.661856e-01, -2.202263e-01, 1.906699e-01, -8.546144e-02, 1.866988e-02, -1.592453e-03),
    10: (0.0, -1.282312e-01, 1.053793e-02, 1.244727e-02, -3.484695e-03, 1.762563e-04, 3.91217e-05, -4.003018e-06),
    11: (-7.398042, -7.150668e-02, 2.321982e-02, -6.598116e-03, 1.19256e-03, -1.310195e-04, 6.778041e-06, 0.0),
    14: (0.0, 2.657448e-02, -2.735655e-03, -2.150187e-05, 3.109329e-05, -2.449452e-06, 6.146904e-08, 0.0),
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
