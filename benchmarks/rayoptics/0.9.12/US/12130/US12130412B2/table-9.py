"""US12130412B2/table-9: miniature camera lens, 5 elements, 3.425 mm, f/2.06. RayOptics 0.9.12.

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
EPD = 3.425 / 2.06
HALF_FIELD = 43.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.215, None),  # 1: stop
    (1.518, 0.482, (1.5444, 55.82)),
    (4.205, 0.034, None),
    (3.455, 0.214, (1.67, 19.39)),
    (2.453, 0.423, None),  # 5
    (50.887, 0.324, (1.5444, 55.82)),
    (101.75, 0.455, None),
    (5.504, 0.582, (1.5444, 55.82)),
    (-2.358, 0.566, None),
    (10.867, 0.432, (1.5346, 55.69)),  # 10
    (1.087, 0.3, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.345, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.6491, 5.7861e-02, 3.5206e-02, -2.9584e-01, 1.5454e+00, -4.992e+00, 9.7842e+00, -1.1692e+01, 7.8086e+00, -2.2699e+00),
    3: (-35.462, -4.5938e-01, 1.2365e+00, -1.0045e+00, -3.5191e+00, 1.207e+01, -1.6448e+01, 1.0615e+01, -2.3446e+00, -3.2429e-01),
    4: (-74.347, -3.0198e-01, 5.1103e-01, 3.1111e+00, -1.9613e+01, 5.5555e+01, -9.4274e+01, 9.92e+01, -6.082e+01, 1.6891e+01),
    5: (-9.2267, -5.2418e-02, 2.5705e-01, 1.5671e+00, -1.0363e+01, 3.0252e+01, -5.0045e+01, 4.9129e+01, -2.8812e+01, 9.103e+00),
    6: (-99.998, -2.3711e-01, -2.4965e-03, 3.7085e-01, -3.0941e+00, 1.3349e+01, -3.5075e+01, 5.3342e+01, -4.3967e+01, 1.5567e+01),
    7: (98.958, -2.2636e-01, 5.3687e-02, -3.4458e-01, 1.4702e+00, -4.0448e+00, 6.4341e+00, -5.8293e+00, 2.6962e+00, -4.528e-01),
    8: (-61.712, -1.2816e-02, -3.2267e-02, -3.5167e-04, 5.0619e-02, -6.4575e-02, 3.6772e-02, -1.0723e-02, 1.5681e-03, -9.1541e-05),
    9: (-3.0046, -6.389e-02, 6.8862e-02, -9.8865e-02, 1.33e-01, -9.5067e-02, 3.7664e-02, -8.505e-03, 1.0333e-03, -5.2611e-05),
    10: (-29.146, -6.4186e-01, 5.7227e-01, -2.9543e-01, 1.0582e-01, -2.683e-02, 4.669e-03, -5.2503e-04, 3.4136e-05, -9.7098e-07),
    11: (-6.6258, -2.464e-01, 1.9799e-01, -9.9939e-02, 3.3775e-02, -7.6869e-03, 1.149e-03, -1.0735e-04, 5.6676e-06, -1.2899e-07),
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
