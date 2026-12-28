"""US10564399B2/embodiment-3: miniature camera lens, 6 elements, 4.865 mm, f/2. RayOptics 0.9.12.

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
EPD = 4.865 / 2
HALF_FIELD = 35.825

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.333, None),  # 1: stop
    (1.839, 0.545, (1.761524, 70.28)),
    (4.539, 0.095, None),
    (6.997, 0.533, (1.516345, 44.85)),
    (18.584, 0.092, None),  # 5
    (8.436, 0.21, (1.800213, 40.61)),
    (2.47, 0.165, None),
    (7.252, 0.575, (1.831248, 55.8)),
    (2641.288, 0.489, None),
    (-3.337, 0.406, (1.785673, 24.17)),  # 10
    (-13.024, 0.041, None),
    (1.917, 0.878, (1.702423, 70.16)),
    (1.759333, 0.541, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.538, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.17792, -2.3428679e-02, 5.600768e-03, -1.536485e-02, 7.887866e-03, -9.343004e-03, 4.600692e-03, -2.95784e-04),
    3: (5.8649, -2.5524061e-02, -4.458618e-02, 3.6577255e-02, 2.474197e-03, -1.3284778e-02, 4.243185e-03, 1.83464e-04),
    4: (3.4598, 2.6548358e-02, -3.3989458e-02, 1.2486726e-02, 4.7489126e-02, -2.4711465e-02, -9.67795e-04, 2.62374e-05),
    5: (205.78, -1.5827241e-02, 9.938978e-03, -1.2989503e-01, 7.3938551e-02, 1.5427879e-02, -1.4848693e-02, 9.60748e-05),
    6: (27.664, -1.0919416e-01, 1.235441e-02, -3.6438632e-02, -3.6019395e-02, 8.8338743e-02, -3.0494264e-02, -3.31314e-05),
    7: (-22.218, -9.420751e-03, 3.9760992e-02, -1.382873e-01, 2.0356668e-01, -1.3072847e-01, 3.1983754e-02, 6.41899e-05),
    8: (-159.11, 1.1283218e-02, -1.9144989e-02, 6.166206e-02, -6.1406932e-02, -1.11819e-03, 2.5533383e-02, -1.2474445e-02),
    9: (4802500.0, -1.0086879e-02, -7.5129033e-02, 1.2764499e-01, -9.7686922e-02, 4.2324392e-02, -6.507931e-03, 2.55629e-04),
    10: (-4.3466, 1.5219093e-01, -3.0390546e-01, 3.5033004e-01, -4.2806441e-01, 3.1908574e-01, -1.1493958e-01, 1.1847723e-02),
    11: (59.035, -1.3257528e-01, 2.0809023e-01, -2.6233508e-01, 1.7514184e-01, -6.4791754e-02, 1.27e-02, -1.05e-03),
    12: (-54.218, -1.3257528e-01, 3.2838504e-02, -2.971369e-03, 1.08582e-04, 4.96e-05, 1.39e-06, -2e-06),
    13: (-18.606, -1.515019e-01, 1.5248461e-02, -3.12978e-03, 1.79049e-04, 1.44e-05, 8.06e-07, -4.1e-07),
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
