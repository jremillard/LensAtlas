"""US8422143B2/embodiment-3: wide-angle lens, 13 elements, 26.75 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 26.75 / 4.1
HALF_FIELD = 47.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (48.954, 2.5, (1.7725, 49.6)),  # 1
    (21.336, 6.76, None),
    (35.596, 2.5, (1.8042, 46.5)),
    (27.789, 0.2, (1.52972, 42.7)),
    (25.145, 5.34, None),  # 5
    (85.493, 2.0, (1.7725, 49.6)),
    (27.446, 5.87, None),
    (-252.845, 4.89, (1.60342, 38)),
    (-54.581, 1.5, (1.58913, 61.2)),
    (-200.39, 3.0, None),  # 10
    (-78.777, 5.0, (1.58913, 61.2)),
    (-35.5, 8.0, None),
    (0.0, 4.0, (1.744, 44.9)),
    (0.0, 10.0, None),
    (38.468, 3.0, (1.62004, 36.3)),  # 15
    (360.226, 5.0, None),
    (0.0, 12.87, None),  # 17: stop
    (134.338, 10.0, (1.4586, 90.2)),
    (-22.362, 1.5, (1.8042, 46.5)),
    (-324.793, 1.35, None),  # 20
    (37.789, 6.25, (1.4586, 90.2)),
    (-37.117, 1.11, None),
    (-80.507, 1.5, (1.8042, 46.5)),
    (21.927, 9.19, (1.58913, 61.2)),
    (-37.401, 62.106113, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -8.564e-06, -6.393e-09, 1.878e-11),
    11: (0.0, 4.258e-06, 1.265e-08, 2.096e-11),
    25: (0.0, 6.469e-06, 3.383e-09, 0.0),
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
