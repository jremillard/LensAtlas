"""US12554178B2/example-7: telephoto lens, 15 elements, 134.8 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 134.8 / 3.5
HALF_FIELD = 9.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.285, 4.47, (1.497, 81.5)),  # 1
    (175.488, 0.1, None),
    (62.007, 6.53, (1.497, 81.5)),
    (-102.174, 1.89, (1.52918, 50)),
    (721.22, 0.2, None),  # 5
    (1038.719, 1.87, (1.59134, 40.1)),
    (33.196, 6.67, (1.49643, 82.3)),
    (219.015, 2.56, None),
    (0.0, 5.01, None),  # 9: stop
    (-60.57, 1.91, (1.51735, 52.4)),  # 10
    (-83.862, 1.93, None),
    (210.422, 2.69, (1.85843, 39.7)),
    (-352.528, 4.2, None),
    (56.588, 3.79, (1.85935, 41.5)),
    (-197.056, 0.99, None),  # 15
    (-50.29, 1.54, (1.497, 81.5)),
    (-75.257, 2.24, None),
    (-93.444, 2.0, (1.60675, 38.4)),
    (45.839, 3.08, None),
    (-561.937, 1.49, (1.7303, 54.6)),  # 20
    (22.413, 3.85, (1.77873, 26.3)),
    (-58.245, 1.33, None),
    (-60.248, 1.56, (1.88984, 28)),
    (32.866, 25.14, None),
    (56.197, 1.68, (1.84676, 23.8)),  # 25
    (41.985, 9.51, (1.5129, 79.2)),
    (-60.618, 37.11, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, 5.80635e-05, -1.95819e-07, 6.45765e-10, -1.20488e-12),
    17: (0.0, 6.03692e-05, -1.96058e-07, 7.21946e-10, -1.50213e-12),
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
