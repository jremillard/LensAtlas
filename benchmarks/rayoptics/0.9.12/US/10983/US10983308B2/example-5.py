"""US10983308B2/example-5: camera lens, 4 elements, 3.39 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.39 / 1.99
HALF_FIELD = 36.54

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.8076, 1.0, (1.63854, 55.4)),  # 1
    (2.7362, 5.5, None),
    (0.0, 0.3, None),  # 3: stop
    (3.6847, 3.9, (1.55332, 71.7)),
    (-6.1678, 0.1, None),  # 5
    (5.2259, 2.05, (1.59349, 67)),
    (-4.3264, 0.075, None),
    (-3.925, 1.45, (1.80518, 25.5)),
    (6.077, 1.4804, None),
    (0.0, 0.7, (1.5168, 64.1)),  # 10
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-0.136753, -6.77628e-04, 5.02571e-05, 2.90234e-05, -2.13743e-06, -4.12303e-07, -5.00323e-08),
    5: (-10.3937, 8.20316e-04, 4.21977e-04, -3.73703e-05, 3.04891e-05, 7.47551e-07, -6.98262e-07),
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
