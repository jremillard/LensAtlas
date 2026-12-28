"""US9618731B2/data-2: wide-angle lens, 6 elements, 2.68 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 2.68 / 2.88
HALF_FIELD = 49.78

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.642, 0.6, (1.7725, 49.6)),  # 1
    (3.333, 1.66, None),
    (10.527, 0.45, (1.6779, 50.7)),
    (2.451, 1.34, None),
    (121.448, 0.96, (1.883, 40.8)),  # 5
    (-8.849, 1.0, None),
    (0.0, 1.8, None),  # 7: stop
    (10.187, 2.11, (1.59201, 67)),
    (-3.357, 0.09, None),
    (8.738, 2.2, (1.48749, 70.2)),  # 10
    (-4.25, 0.46, (1.89286, 20.4)),
    (-60.727, 2.65, None),
    (0.0, 0.2, (1.51633, 64.1)),
    (0.0, 1.03, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -2.54592e-03, 1.09793e-04, 0.0),
    9: (0.0, 2.97969e-03, -4.04537e-05, 2.97203e-05),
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
