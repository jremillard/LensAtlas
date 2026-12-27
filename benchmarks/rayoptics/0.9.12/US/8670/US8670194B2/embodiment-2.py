"""US8670194B2/embodiment-2: camera lens, 6 elements, 14.5 mm, f/2.58. RayOptics 0.9.12.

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
EPD = 14.5 / 2.58
HALF_FIELD = 37.2105

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (51.9571, 0.5, (1.48749, 70.4)),  # 1
    (9.1546, 3.3106, None),
    (15.4098, 2.6208, (1.80825, 40.9)),
    (68.2699, 3.981, None),
    (0.0, 3.5632, None),  # 5: stop
    (0.0, 1.5746, None),
    (-6.1257, 0.5, (1.75211, 25)),
    (229.167, 2.7588, (1.883, 40.8)),
    (-10.1817, 0.2, None),
    (32.733, 4.2114, (1.66547, 55.2)),  # 10
    (-11.6377, 2.4263, None),
    (-286.4565, 0.9, (1.684, 31.3)),
    (53.169, 15.152092, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 1.99e-05, 4.7e-06, -1.98e-07, 3.95e-09, -3.4e-11, 0.0),
    4: (0.0, -4.01e-05, 1.06e-05, -8.67e-07, 3.37e-08, -6.64e-10, 5.11e-12),
    10: (0.0, -2.71e-05, 9.65e-07, -2.36e-08, 1.99e-10, 0.0, 0.0),
    11: (0.0, 1.72e-04, -7.87e-07, 3.15e-08, -5.6e-10, 4.2e-12, 0.0),
    12: (0.0, 3.96e-05, -1.24e-06, 1.41e-08, -8.76e-11, 2.33e-13, 0.0),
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
