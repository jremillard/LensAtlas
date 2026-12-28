"""US11169363B2/example-7: miniature camera lens, 7 elements, 4.24 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.24 / 1.95
HALF_FIELD = 39.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.9294, 0.24, (1.544, 55.57)),  # 1
    (14.3304, 0.24, None),
    (0.0, -0.2, None),  # 3: stop
    (5.3991, 0.5852, (1.544, 55.57)),
    (-7.7527, 0.0516, None),  # 5
    (5.2998, 0.24, (1.671, 19.24)),
    (2.6277, 0.5998, None),
    (7.6345, 0.24, (1.635, 23.97)),
    (3.8501, 0.2278, None),
    (-2.8903, 0.4936, (1.544, 55.57)),  # 10
    (-1.8789, 0.0294, None),
    (5.4624, 0.507, (1.65, 21.54)),
    (-27.6093, 0.3737, None),
    (3.6274, 0.3842, (1.544, 55.57)),
    (1.2986, 0.5, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.5561, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.273506, -6.363624e-02, -6.683423e-02, 6.105317e-02, -4.374363e-02, 2.183071e-02, -4.205314e-03, 0.0),
    2: (22.9373, 6.39537e-02, -1.102739e-01, 5.675269e-02, -4.17364e-02, 2.757658e-02, -6.369764e-03, 0.0),
    4: (7.610019, 1.583868e-01, -7.843706e-02, 3.548401e-02, -2.201527e-02, 8.634796e-03, 0.0, 0.0),
    5: (-90.0, -8.052199e-02, 1.560128e-01, -1.515987e-01, 6.902394e-02, -1.065006e-02, 2.588401e-04, 0.0),
    6: (-90.0, -3.766954e-02, 1.642708e-01, -1.692029e-01, 6.637171e-02, 1.164281e-02, -1.149606e-02, 0.0),
    7: (-8.406196, 1.340122e-02, 6.948911e-02, -4.433202e-03, -6.131743e-02, 6.689665e-02, -2.002134e-02, 0.0),
    8: (-90.0, -2.714333e-01, 2.395019e-01, -3.133936e-01, 2.068784e-01, -6.891839e-02, 1.490099e-02, -8.22612e-05),
    9: (-90.0, -1.432187e-01, 7.670918e-02, -6.386294e-02, -1.388687e-02, 4.042592e-02, -2.21549e-02, 5.123618e-03),
    10: (-7.594036, -8.265673e-02, 1.476087e-01, -1.191639e-01, 4.699863e-02, -7.892246e-03, 0.0, 0.0),
    11: (-0.7301365, -1.247012e-01, 2.317471e-01, -3.403285e-01, 3.226701e-01, -1.616946e-01, 4.043754e-02, -4.03152e-03),
    12: (-90.0, 5.147731e-02, -1.035505e-01, 7.204063e-02, -2.640183e-02, 3.901291e-03, 4.237071e-05, -4.398359e-05),
    13: (0.0, 6.318201e-02, -1.00913e-01, 6.643314e-02, -2.4777e-02, 4.973245e-03, -4.908903e-04, 1.819654e-05),
    14: (0.2266493, -2.859274e-01, 1.17514e-01, -3.60963e-02, 8.8401e-03, -1.40418e-03, 1.20377e-04, -4.200977e-06),
    15: (-4.739544, -1.40582e-01, 6.544975e-02, -2.1196e-02, 4.272165e-03, -4.984558e-04, 3.010803e-05, -7.162801e-07),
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
