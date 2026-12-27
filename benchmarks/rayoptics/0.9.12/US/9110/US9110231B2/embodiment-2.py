"""US9110231B2/embodiment-2: camera lens, 9 elements, 1 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1 / 2.08
HALF_FIELD = 43.712

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.8829, 0.0601, (1.48749, 70.4)),  # 1
    (0.5475, 0.4304, None),
    (-3.7039, 0.0515, (1.658, 36.9)),
    (1.9609, 0.0384, None),
    (1.2257, 0.1432, (2.001, 29.1)),  # 5
    (-3.9627, 0.0793, None),
    (-1.6672, 0.0515, (1.72825, 28.3)),
    (0.6622, 0.2377, (1.8042, 46.5)),
    (-1.1806, 0.0644, None),
    (0.0, 0.3081, None),  # 10: stop
    (-0.9781, 0.0473, (1.88661, 35)),
    (-8.7333, 0.0563, None),
    (-1.6107, 0.1066, (1.8042, 46.5)),
    (-0.7618, 0.0043, None),
    (-4.4853, 0.2577, (1.72916, 54.7)),  # 15
    (-0.6764, 0.0644, None),
    (-1.948, 0.0515, (1.75211, 25)),
    (7.9207, 1.037749, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.45288e-01, -2.74546e-02, -2.30199e+00, 6.56186e+00, -2.75505e+01),
    11: (0.0, -1.45027e+00, 1.6949e-01, -5.62269e+01, 3.35282e+02, -1.59966e+03),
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
