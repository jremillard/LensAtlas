"""US9122040B2/table-7: wide-angle lens, 11 elements, 4.4 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 4.4 / 1.4
HALF_FIELD = 50.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.063, 2.507, (1.6935, 53.2)),  # 1
    (13.747, 5.014, None),
    (18.645, 1.8, (1.7725, 49.6)),
    (11.252, 4.203, None),
    (-202.176, 1.4, (1.618, 63.4)),  # 5
    (9.922, 9.396, None),
    (22.295, 3.227, (1.90366, 31.3)),
    (-46.657, 1.659, None),
    (-15.83, 1.2, (1.84666, 23.8)),
    (-24.909, 0.111, None),  # 10
    (26.158, 3.2, (1.48749, 70.4)),
    (-20.155, 2.0, None),
    (0.0, 4.191, None),  # 13: stop
    (-9.64, 0.8, (1.6727, 32.2)),
    (8.529, 3.642, (1.497, 81.6)),  # 15
    (-12.227, 0.1, None),
    (13.218, 3.808, (1.85135, 40.1)),
    (-21.329, 0.8, None),
    (26.725, 0.8, (1.90366, 31.3)),
    (7.0, 3.651, (1.48749, 70.4)),  # 20
    (-45.945, 4.0, None),
    (0.0, 1.1, (1.51633, 64.1)),
    (0.0, 2.006653, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 8.835e-05, -2.794e-07, 4.034e-10),
    2: (0.0, 8.188e-05, 2.279e-07, -4.562e-09),
    17: (0.0, -1.464e-04, -4.667e-07, 0.0),
    18: (0.0, 3.429e-06, -9.581e-07, 0.0),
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
