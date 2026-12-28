"""US8422143B2/embodiment-2: wide-angle lens, 14 elements, 25.71 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 25.71 / 4.1
HALF_FIELD = 54.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (58.874, 3.0, (1.83481, 42.7)),  # 1
    (26.785, 14.69, None),
    (48.991, 4.0, (1.8061, 40.7)),
    (26.493, 14.47, None),
    (-71.737, 2.5, (1.618, 63.4)),  # 5
    (71.737, 2.34, None),
    (184.266, 9.33, (1.6727, 32.2)),
    (-30.158, 2.5, (1.84666, 23.8)),
    (149.776, 1.66, None),
    (61.757, 0.2, (1.52972, 42.7)),  # 10
    (75.302, 10.16, (1.58267, 46.6)),
    (-34.896, 13.05, None),
    (0.0, 3.0, (1.51633, 64.1)),
    (0.0, 5.0, None),
    (47.152, 3.89, (1.84666, 23.8)),  # 15
    (-94.756, 1.5, (1.51742, 52.2)),
    (38.948, 5.0, None),
    (0.0, 12.79, None),  # 18: stop
    (28.083, 4.4, (1.4586, 90.2)),
    (-64.295, 1.5, (1.834, 37.3)),  # 20
    (25.283, 8.12, (1.48749, 70.4)),
    (-40.321, 0.95, None),
    (-86.642, 1.5, (1.90366, 31.3)),
    (39.9, 7.73, (1.58913, 61.2)),
    (-32.524, 60.490762, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 8.062e-06, -2.103e-09, 7.168e-12),
    10: (0.0, -9.285e-06, 9.335e-09, -4.413e-12),
    25: (0.0, 4.918e-06, 2.318e-09, 0.0),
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
