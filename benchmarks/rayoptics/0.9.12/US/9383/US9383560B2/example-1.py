"""US9383560B2/example-1: camera lens, 15 elements, 1 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 1 / 1.6
HALF_FIELD = 35.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.9729, 0.2493, (1.491, 57.58)),  # 1: stop
    (8.5165, 0.3283, None),
    (3.8564, 0.1402, (1.497, 81.54)),
    (1.7121, 1.0055, None),
    (-4.5488, 0.1194, (1.71736, 29.52)),  # 5
    (4.4317, 2.3499, None),
    (-15.9523, 0.3187, (1.7859, 44.2)),
    (-4.6473, 0.2361, None),
    (4.782, 0.3245, (1.804, 46.57)),
    (29.2817, 0.8163, None),  # 10
    (3.5604, 0.3879, (1.7725, 49.6)),
    (-8.9003, 0.1039, (1.497, 81.54)),
    (5.1578, 0.5718, None),
    (-9.8089, 0.0779, (1.713, 53.87)),
    (4.2975, 1.5311, None),  # 15
    (4.0839, 0.061, (1.80518, 25.42)),
    (2.249, 0.0942, None),
    (7.3146, 0.2033, (1.7859, 44.2)),
    (-3.7179, 0.1197, None),
    (-1.5994, 0.0919, (1.7552, 27.51)),  # 20
    (2.6759, 0.389, (1.618, 63.33)),
    (-2.2984, 0.0208, None),
    (4.7, 0.3015, (1.497, 81.54)),
    (-6.161, 0.2387, None),
    (-17.3546, 0.2049, (1.80518, 25.42)),  # 25
    (-5.0225, 0.0736, None),
    (9.5064, 0.3156, (1.713, 53.87)),
    (-4.5489, 0.8654, None),
    (0.0, 1.5059, (1.51633, 64.14)),
    (0.0, 0.00012, None),  # 30
]

ASPHERES = {  # surface: K, A4, A5, ... A15
    1: (85.8766, 1.19164e-02, -1.49525e-03, -1.82533e-05, -4.12637e-04, 3.53057e-05, -7.27553e-06, 1.96616e-06, -2.24256e-06, 1.78086e-06, -2.38858e-07, -1.60083e-07, -4.12755e-08),
    2: (-5.64908, 3.50742e-03, 2.30167e-04, -4.43147e-04, -4.91266e-04, 7.4921e-05, -1.83759e-05, -3.89986e-06, 9.25767e-07, 3.43131e-07, -2.71708e-07, 1.50625e-07, -4.61108e-08),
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[27:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
