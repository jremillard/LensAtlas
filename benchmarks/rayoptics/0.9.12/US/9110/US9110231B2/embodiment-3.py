"""US9110231B2/embodiment-3: camera lens, 12 elements, 1 mm, f/1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1 / 1.46
HALF_FIELD = 43.6782

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.056, 0.0687, (1.58913, 61.3)),  # 1
    (0.7369, 0.6922, None),
    (-1.6976, 0.0516, (1.64769, 33.8)),
    (6.0142, 0.2088, (2.001, 29.1)),
    (-1.4828, 0.0198, None),  # 5
    (-1.3085, 0.0516, (1.59551, 39.2)),
    (6.582, 0.0043, None),
    (1.3845, 0.3124, (1.83481, 42.7)),
    (-1.2822, 0.043, (1.75211, 25)),
    (0.9947, 0.2127, (2.001, 29.1)),  # 10
    (50.1627, 0.1222, None),
    (0.0, 0.0859, None),  # 12: stop
    (3.188, 0.0722, (1.83481, 42.7)),
    (140.5228, 0.2835, None),
    (-1.0745, 0.0387, (1.82115, 24.1)),  # 15
    (-3.6069, 0.0243, None),
    (16.2794, 0.275, (1.7725, 49.6)),
    (-0.7267, 0.0429, None),
    (-1.2452, 0.4444, (1.84666, 23.8)),
    (-1.4448, 0.1151, None),  # 20
    (-1.6369, 0.043, (1.82115, 24.1)),
    (-6.145, 0.481829, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, -8.91809e-01, 1.27191e+00, -3.32429e+01, 1.80817e+02, -5.18316e+02),
    21: (0.0, -1.60275e+00, 6.36984e+00, -2.08901e+01, 3.46768e+01, -2.69215e+01),
    22: (0.0, -1.44294e+00, 5.52201e+00, -1.57181e+01, 2.30984e+01, -1.41666e+01),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
