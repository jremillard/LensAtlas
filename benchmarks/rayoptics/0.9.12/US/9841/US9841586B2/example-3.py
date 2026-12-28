"""US9841586B2/example-3: camera lens, 7 elements, 25.71 mm, f/1.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 25.71 / 1.74
HALF_FIELD = 22.8143

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.3474, 4.8241, (1.90366, 31.3)),  # 1
    (95.3193, 3.5, None),
    (51.307, 1.2, (1.48749, 70.4)),
    (9.2256, 13.5, None),
    (-19.4346, 1.0, (1.6355, 23.9)),  # 5
    (51.7527, 1.1622, None),
    (0.0, 0.0, None),  # 7: stop
    (86.2971, 4.8292, (1.72916, 54.7)),
    (-15.8366, 0.2, None),
    (32.5486, 7.0547, (1.5338, 55.6)),  # 10
    (-21.7061, 1.9, None),
    (-90.7955, 1.4, (1.6355, 23.9)),
    (14.573, 7.2076, None),
    (42.2409, 5.7677, (1.92119, 24)),
    (-49.7139, 14.2545, None),  # 15
    (0.0, 4.2, (1.5168, 64.2)),
    (0.0, 0.999831, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -7.669e-05, 0.0, 0.0, 0.0),
    10: (0.0, -1.28009e-05, -8.00822e-08, 0.0, 0.0),
    12: (0.0, -6.90258e-06, -7.04833e-08, 3.07942e-10, -4.21582e-13),
    13: (0.0, -3.69945e-05, -1.61692e-07, -3.62657e-10, 0.0),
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
