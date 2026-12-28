"""US8587880B2/example-3: camera lens, 8 elements, 27.31 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 27.31 / 2.05
HALF_FIELD = 27.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.476, 0.91, (1.801, 35)),  # 1
    (8.028, 5.02, (1.83481, 42.7)),
    (93.997, 3.93, None),
    (0.0, 3.29, None),  # 4: stop
    (-16.894, 2.3, (1.83481, 42.7)),  # 5
    (-12.627, 0.49, None),
    (-9.794, 0.91, (1.5927, 35.3)),
    (13.214, 7.08, (1.83481, 42.7)),
    (-16.648, 0.5, None),
    (377.96, 3.59, (1.6935, 53.2)),  # 10
    (-553.78, 3.99, None),
    (-13.326, 1.1, (1.76182, 26.5)),
    (-28.134, 0.2, None),
    (27.317, 2.49, (1.83481, 42.7)),
    (38.133, 2.8, None),  # 15
    (0.0, 2.33, (1.5168, 64.2)),
    (0.0, 4.053477, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    10: (-1.0, -6.6965837e-04, 3.931365e-04, -1.3659964e-04, 2.1878484e-05, -1.3010332e-06, -5.7622762e-08, 6.1319096e-10, 5.2758464e-10, 6.2675907e-11, 2.2249927e-12, -4.5830779e-13, -7.62275e-14, -6.9575454e-15, -3.8512124e-16, -8.3667533e-17, 1.1460958e-17, 9.5111154e-18, -8.8840709e-19),
    11: (-1.0, -1.5416151e-03, 2.0514481e-03, -1.5595949e-03, 6.9343117e-04, -1.7579514e-04, 2.2938492e-05, -1.2474966e-06, 1.7599233e-07, -6.314183e-08, 5.2062503e-09, 6.6786641e-10, -9.4598795e-11, -3.2251128e-12, 5.9849831e-13, 2.3319415e-14, -1.1807126e-15, -3.5026568e-16, 1.8755592e-17),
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
