"""US8854747B2/example-4: camera lens, 7 elements, 24 mm, f/2. RayOptics 0.9.12.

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
EPD = 24 / 2
HALF_FIELD = 29.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-36.727, 0.7, (1.51742, 52.4)),  # 1
    (13.436, 0.75, None),
    (15.011, 3.47, (1.83481, 42.7)),
    (-94.93, 2.78, None),
    (0.0, 2.82, None),  # 5: stop
    (19.386, 4.76, (1.883, 40.8)),
    (-11.085, 0.8, (1.80518, 25.4)),
    (21.32, 3.52, None),
    (-9.401, 0.8, (1.57501, 41.5)),
    (101.86, 0.25, None),  # 10
    (45.88, 5.45, (1.883, 40.8)),
    (-17.606, 1.53, None),
    (452.112, 3.57, (1.58313, 59.4)),
    (-60.013, 12.49, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -1.12157e-04, -8.38411e-07, -2.87693e-09, -5.11562e-11, 2.74733e-13),
    14: (0.0, -1.69977e-05, -6.43681e-07, -2.41312e-09, 2.73124e-11, -4.11866e-14),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
