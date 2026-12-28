"""US9383560B2/example-3: camera lens, 16 elements, 1 mm, f/1.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1 / 1.61
HALF_FIELD = 35.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.784, 0.2476, (1.491, 57.58)),  # 1: stop
    (7.99, 0.2261, None),
    (2.895, 0.1392, (1.497, 81.54)),
    (1.7291, 0.8282, None),
    (0.0, 0.1289, (1.58913, 61.14)),  # 5
    (11.1718, 0.3375, None),
    (-4.2294, 0.1186, (1.69895, 30.13)),
    (3.8682, 2.3432, None),
    (-47.8392, 0.3496, (1.7859, 44.2)),
    (-4.9583, 0.0625, None),  # 10
    (5.0622, 0.31, (1.804, 46.57)),
    (27.803, 0.601, None),
    (3.8589, 0.4383, (1.7725, 49.6)),
    (-7.3021, 0.1239, (1.56384, 60.67)),
    (7.3788, 0.6821, None),  # 15
    (-10.0913, 0.1039, (1.713, 53.87)),
    (4.0912, 1.4715, None),
    (4.1957, 0.0605, (1.80518, 25.42)),
    (2.3274, 0.0804, None),
    (5.9084, 0.2063, (1.7859, 44.2)),  # 20
    (-3.6379, 0.0988, None),
    (-1.7201, 0.0913, (1.7552, 27.51)),
    (2.4768, 0.3439, (1.618, 63.33)),
    (-2.5252, 0.3825, None),
    (7.3269, 0.305, (1.497, 81.54)),  # 25
    (-4.1728, 0.0155, None),
    (20.196, 0.1676, (1.80518, 25.42)),
    (-20.7146, 0.1132, None),
    (7.9827, 0.3056, (1.713, 53.87)),
    (-4.6811, 0.7994, None),  # 30
    (0.0, 1.4956, (1.51633, 64.14)),
    (0.0, 0.035427, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A15
    1: (87.9885, 1.33243e-02, -1.97178e-03, -1.72635e-04, -4.52789e-04, 4.03943e-05, -4.91652e-06, 1.87561e-06, -2.63632e-06, 1.58183e-06, -1.45694e-07, -1.30284e-07, -1.41964e-08),
    2: (-0.558687, 3.09175e-03, 3.64395e-04, -3.38774e-04, -5.97589e-04, -3.20819e-04, 1.65023e-04, -3.31414e-06, -3.86767e-06, 5.03858e-07, -7.53136e-08, 1.60581e-07, -7.6097e-08),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
# From surface 30, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[29:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
