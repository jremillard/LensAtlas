"""US11467385B2/example-6: camera lens, 15 elements, 87.58 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 87.58 / 2.92
HALF_FIELD = 13.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (500.0, 3.41, (1.59282, 68.6)),  # 1
    (-157.319, 0.1, None),
    (50.189, 5.3, (1.72916, 54.7)),
    (-986.012, 1.29, None),
    (-219.904, 1.06, (1.92286, 20.9)),  # 5
    (228.546, 0.03, None),
    (117.713, 1.36, (2.00069, 25.5)),
    (49.166, -0.07, None),
    (41.015, 6.89, (1.59522, 67.7)),
    (-83.063, 0.61, None),  # 10
    (1295.851, 0.94, (1.816, 46.6)),
    (29.227, 5.23, None),
    (-55.392, 0.63, (1.6935, 50.8)),
    (29.582, 4.14, (1.92286, 20.9)),
    (539.95, 28.36, None),  # 15
    (0.0, 1.79, None),  # 16: stop
    (106.286, 5.53, (1.59522, 67.7)),
    (-43.684, 3.02, None),
    (62.655, 6.12, (1.59522, 67.7)),
    (-30.037, 0.94, (2.00069, 25.5)),  # 20
    (-54.423, 0.97, None),
    (-42.852, 1.08, (1.59282, 68.6)),
    (40.106, 20.65, None),
    (-181.857, 4.82, (1.6993, 51.1)),
    (-34.638, 37.8, None),  # 25
    (-66.535, 1.19, (2.00069, 25.5)),
    (94.11, 1.29, None),
    (94.11, 3.22, (1.48749, 70.2)),
    (-300.0, 12.27, None),
    (0.0, 1.5, (1.51633, 64.1)),  # 30
    (0.0, 0.44, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 2.58513e-06, -4.47243e-10, 1.68012e-12),
    18: (0.0, 9.95902e-07, -3.39682e-11, -1.43118e-12),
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
