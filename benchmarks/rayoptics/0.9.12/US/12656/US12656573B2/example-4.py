"""US12656573B2/example-4: camera lens, 7 elements, 12.4 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 12.4 / 1.2
HALF_FIELD = 32.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-13.868, 1.0, (1.56732, 42.8)),  # 1
    (50.002, 0.36, None),
    (12.482, 1.5, (2.001, 29.1)),
    (22.261, 1.76, None),
    (0.0, -0.81, None),  # 5: stop
    (13.699, 2.63, (1.76802, 49.2)),
    (-38.118, 0.1, None),
    (17.204, 3.11, (1.497, 81.5)),
    (-16.333, 0.46, (1.89286, 20.4)),
    (14.0, 0.49, None),  # 10
    (18.318, 3.8, (2.001, 29.1)),
    (-22.325, 4.22, None),
    (-19.695, 1.2, (1.5311, 55.9)),
    (16.255, 0.97, None),
    (0.0, 1.0, (1.51633, 64.1)),  # 15
    (0.0, 0.45, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.54601e-04, 7.86515e-07, -4.25057e-08, 0.0, 0.0),
    7: (0.0, 9.17321e-05, 4.92069e-08, -2.57543e-08, 0.0, 0.0),
    13: (0.0, -3.60228e-03, 1.48933e-04, -5.68173e-06, 1.33854e-07, -1.40815e-09),
    14: (0.0, -2.44186e-03, 9.07676e-05, -2.27946e-06, 3.20157e-08, -1.96449e-10),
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
