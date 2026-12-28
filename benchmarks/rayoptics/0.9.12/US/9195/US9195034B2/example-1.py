"""US9195034B2/example-1: camera lens, 14 elements, 1 mm, f/1.7. RayOptics 0.9.12.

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
    (-5.5311, 0.5422, (1.491, 57.58)),  # 1
    (-32.4914, 0.513, None),
    (6.0708, 0.1782, (1.618, 63.33)),
    (1.6963, 1.2148, None),
    (-3.8201, 0.172, (1.7725, 49.6)),  # 5
    (4.3042, 1.1666, None),
    (10.8345, 0.1324, (1.7552, 27.51)),
    (3.1059, 1.3386, (1.70154, 41.24)),
    (-5.635, 1.032, None),
    (4.8471, 0.8598, (1.62041, 60.29)),  # 10
    (-10.3419, 1.649, None),
    (0.0, 1.5917, None),  # 12: stop
    (-1.9706, 0.0774, (1.7725, 49.6)),
    (5.0543, 0.0662, None),
    (3.0076, 0.4953, (1.56732, 42.82)),  # 15
    (-2.5364, 0.3801, None),
    (7.4621, 0.6971, (1.48749, 70.23)),
    (-1.6557, 0.0115, None),
    (-1.6244, 0.117, (1.7725, 49.6)),
    (2.8965, 0.6659, (1.497, 81.54)),  # 20
    (-2.9107, 0.031, None),
    (8.0375, 0.7134, (1.497, 81.54)),
    (-2.5409, 0.1162, (1.84666, 23.78)),
    (-3.8526, 0.0309, None),
    (4.1028, 0.572, (1.58913, 61.14)),  # 25
    (-10.8189, 1.1967, None),
    (0.0, 2.2461, (1.51633, 64.14)),
    (0.0, 0.000379, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-0.2, 2.95993e-02, 3.74615e-02, -1.52541e-02, 1.11742e-03, 4.54349e-04, -3.14255e-05, -1.27594e-05, -1.02978e-07, 1.82386e-07, 1.39431e-08),
    2: (-3.79783, 3.55802e-02, 1.91176e-02, -2.95152e-03, -1.49329e-03, -2.34012e-04, 2.50886e-05, 2.46782e-05, 4.20409e-06, 8.03895e-07, -5.64113e-07),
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
