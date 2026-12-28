"""US9291800B2/example-5: wide-angle lens, 6 elements, 2 mm, f/1.44. RayOptics 0.9.12.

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
EPD = 2 / 1.44
HALF_FIELD = 59.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.783, 0.8, (1.7725, 49.6)),  # 1
    (5.451, 2.19, None),
    (6.519, 0.8, (1.55332, 71.7)),
    (2.139, 4.69, None),
    (18.835, 3.22, (1.95906, 17.5)),  # 5
    (-44.018, 1.89, None),
    (0.0, 0.71, None),  # 7: stop
    (8.237, 3.4, (1.43875, 94.9)),
    (-4.044, 0.8, (1.95906, 17.5)),
    (-7.68, 0.53, None),  # 10
    (9.309, 3.13, (1.55332, 71.7)),
    (-4.944, 3.9, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-2.13664, -1.03063e-04, -1.07352e-04, 7.73577e-06, -2.2929e-07, 2.97657e-09),
    4: (-0.960291, 2.24345e-04, -3.85137e-04, 2.07413e-05, -4.35811e-07, 2.73398e-08),
    11: (-2.31297, -3.55059e-04, 2.80314e-05, 6.45316e-06, -1.0493e-07, 1.40978e-09),
    12: (-4.62509, -1.10781e-03, 1.05266e-04, 4.66334e-06, -4.58068e-07, 4.11357e-08),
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
