"""US9618731B2/data-3: wide-angle lens, 6 elements, 2.57 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 2.57 / 2.88
HALF_FIELD = 50.92

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.295, 0.6, (1.83481, 42.7)),  # 1
    (3.377, 1.19, None),
    (4.947, 0.64, (1.95906, 17.5)),
    (4.947, 0.45, (1.54701, 46.2)),
    (1.941, 2.01, None),  # 5
    (0.0, 1.03, None),  # 6: stop
    (8.696, 3.74, (1.8208, 42.7)),
    (-3.464, 0.12, None),
    (82.587, 2.14, (1.741, 52.6)),
    (-3.814, 0.49, (2.1042, 17)),  # 10
    (-15.73, 2.93, None),
    (0.0, 0.2, (1.51633, 64.1)),
    (0.0, 1.01, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.88086e-03, 1.29962e-04, -1.33757e-05, 0.0),
    7: (0.0, -2.70061e-03, 3.58514e-04, 0.0, 0.0),
    8: (0.0, 3.42379e-03, 2.1641e-04, -1.74455e-05, 3.44742e-06),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
