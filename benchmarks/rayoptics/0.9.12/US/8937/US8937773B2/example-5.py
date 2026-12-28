"""US8937773B2/example-5: wide-angle lens, 11 elements, 1 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1 / 2.6
HALF_FIELD = 58.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.441, 0.7757, (1.491, 57.58)),  # 1
    (-4.8551, 1.3268, None),
    (12.1084, 0.3051, (1.70154, 41.24)),
    (2.6236, 1.4198, None),
    (-22.0583, 0.2179, (1.63854, 55.38)),  # 5
    (2.5952, 2.3558, None),
    (18.5908, 0.2179, (1.63854, 55.38)),
    (3.7451, 0.9278, (1.62004, 36.26)),
    (-11.1601, 0.1646, None),
    (2.8442, 1.3349, (1.51742, 52.43)),  # 10
    (-17.7385, 1.2984, None),
    (-3.7812, 0.1743, (1.83481, 42.73)),
    (3.925, 0.0405, None),
    (2.028, 0.8538, (1.58313, 59.46)),
    (-3.3495, 0.1222, None),  # 15: stop
    (11.9311, 0.5627, (1.497, 81.54)),
    (-1.6839, 0.0291, None),
    (-2.405, 0.1453, (1.834, 37.16)),
    (3.2735, 0.7133, (1.497, 81.54)),
    (-1.9744, 2.8609, None),  # 20
    (0.0, 0.1525, (1.51633, 64.14)),
    (0.0, 0.162, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (-1.0, 7.1321304e-02, 1.8140593e-02, -1.3147468e-02, 2.175255e-03, 8.116849e-05, -2.8798139e-05, -5.4268586e-06, 6.514541e-08, 1.4343865e-07, 2.2322755e-08, 4.7702575e-09, -2.6524152e-09, 2.9538462e-10, -4.2987997e-11, 7.8571347e-13, 3.4514891e-13, 2.4449731e-13, -3.3445492e-14),
    2: (-1.0, 7.6068846e-02, -1.3803933e-03, -3.4702252e-04, -4.3248893e-04, -5.233324e-05, 1.0248983e-05, 3.6093829e-06, 1.0013731e-06, -7.8314341e-08, -1.4918061e-08, -6.196902e-09, 3.6199429e-10, -1.4834477e-09, 1.7882098e-10, 0.0, 0.0, 0.0, 0.0),
    14: (-0.29756785, 0.0, -7.0437671e-03, 0.0, -8.8449961e-03, 0.0, 1.2311124e-01, 0.0, -2.7055496e-01, 0.0, 2.2131035e-01, 0.0, 1.398177e-02, 0.0, -8.2294199e-02, 0.0, 0.0, 0.0, 0.0),
    15: (-2.8201517, 0.0, 5.8478488e-02, 0.0, 1.0772767e-02, 0.0, -1.9305377e-02, 0.0, 3.591392e-01, 0.0, -9.8338222e-01, 0.0, 1.1313234e+00, 0.0, -4.8463311e-01, 2.434004e-11, 4.939994e-12, 7.3225666e-13, -3.5979861e-13),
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
