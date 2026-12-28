"""US9195034B2/example-2: camera lens, 14 elements, 1 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1 / 1.7
HALF_FIELD = 42.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-5.5313, 0.5422, (1.491, 57.58)),  # 1
    (-32.4926, 0.5862, None),
    (5.6888, 0.1782, (1.618, 63.33)),
    (1.6301, 1.2614, None),
    (-3.2295, 0.1492, (1.7725, 49.6)),  # 5
    (4.8073, 0.7384, None),
    (9.0892, 0.1367, (1.7552, 27.51)),
    (2.8497, 1.3279, (1.70154, 41.24)),
    (-4.6773, 1.9525, None),
    (4.6246, 0.7603, (1.62041, 60.29)),  # 10
    (-9.2442, 1.0917, None),
    (0.0, 1.573, None),  # 12: stop
    (-2.1123, 0.0929, (1.7725, 49.6)),
    (5.21, 0.1295, None),
    (2.9854, 0.5059, (1.56732, 42.82)),  # 15
    (-2.8702, 0.4191, None),
    (8.8617, 0.6972, (1.48749, 70.23)),
    (-1.7401, 0.0115, None),
    (-1.703, 0.1403, (1.7725, 49.6)),
    (2.7769, 0.6552, (1.497, 81.54)),  # 20
    (-3.0533, 0.031, None),
    (7.0838, 0.6949, (1.497, 81.54)),
    (-2.5543, 0.1398, (1.84666, 23.78)),
    (-4.071, 0.031, None),
    (3.8327, 0.5062, (1.58913, 61.14)),  # 25
    (-15.2348, 1.1958, None),
    (0.0, 2.2462, (1.51633, 64.14)),
    (0.0, 0.000158, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-0.2, 2.9597e-02, 3.74571e-02, -1.52517e-02, 1.11721e-03, 4.54244e-04, -3.1417e-05, -1.27554e-05, -1.02943e-07, 1.82316e-07, 1.39372e-08),
    2: (-3.79783, 3.55774e-02, 1.91154e-02, -2.95106e-03, -1.493e-03, -2.33958e-04, 2.50818e-05, 2.46706e-05, 4.20262e-06, 8.03585e-07, -5.63873e-07),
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
