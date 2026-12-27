"""US8400719B2/example-2: camera lens, 9 elements, 16.987 mm, f/1.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 16.987 / 1.77
HALF_FIELD = 32.9941

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.4087, 2.9845, (1.894, 35.1)),  # 1
    (68.8463, 0.2, None),
    (39.2891, 1.0, (1.51788, 70.1)),
    (11.6521, 11.182, None),
    (0.0, 4.07, None),  # 5: stop
    (-9.3839, 0.7, (1.75018, 26.9)),
    (27.947, 0.01, (1.56732, 42.8)),
    (27.947, 3.5055, (1.883, 40.8)),
    (-14.1399, 0.2, None),
    (18.8335, 5.4962, (1.883, 40.8)),  # 10
    (-22.7906, 0.01, (1.56732, 42.8)),
    (-22.7906, 0.7, (1.63911, 33.6)),
    (15.9169, 1.1303, None),
    (24.7666, 2.586, (1.68863, 52.9)),
    (-56.9936, 16.221325, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -4.57047e-06, 1.32032e-09, 0.0),
    15: (-1.0, 9.04831e-05, 3.96224e-08, 4.6774e-09),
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
