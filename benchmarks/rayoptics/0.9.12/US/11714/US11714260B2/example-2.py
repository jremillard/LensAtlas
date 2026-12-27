"""US11714260B2/example-2: wide-angle lens, 11 elements, 20.6 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 20.6 / 1.85
HALF_FIELD = 46.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.658, 1.57, (1.48749, 70.2)),  # 1
    (17.433, 7.73, None),
    (82.62, 1.5, (1.48749, 70.2)),
    (22.068, 13.94, None),
    (28.055, 5.75, (1.90043, 37.4)),  # 5
    (-26.19, 1.0, (1.8, 29.8)),
    (-678.364, 6.06, None),
    (0.0, 2.86, None),  # 8: stop
    (74.46, 1.4, (1.7725, 49.6)),
    (-3498.619, 2.98, None),  # 10
    (-20.479, 1.0, (1.85478, 24.8)),
    (30.759, 3.15, (1.497, 81.5)),
    (-76.152, 0.29, None),
    (107.343, 4.13, (1.58313, 59.4)),
    (-42.035, 0.15, None),  # 15
    (108.394, 4.96, (1.8515, 40.8)),
    (-35.438, 1.5, None),
    (-72.427, 1.84, (1.83481, 42.7)),
    (-45.108, 10.5, None),
    (-23.819, 1.57, (1.51742, 52.4)),  # 20
    (-53.298, 11.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, 2.14904e-05, -6.26885e-09, 3.11936e-10, -1.9659e-12, 3.25155e-15),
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
