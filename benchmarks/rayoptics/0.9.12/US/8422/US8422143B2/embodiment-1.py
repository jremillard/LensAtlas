"""US8422143B2/embodiment-1: wide-angle lens, 12 elements, 25.69 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 25.69 / 4.1
HALF_FIELD = 54.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (78.423, 3.0, (1.83481, 42.7)),  # 1
    (30.589, 11.0, None),
    (56.395, 7.0, (1.73077, 40.5)),
    (27.48, 16.17, None),
    (-112.052, 2.5, (1.618, 63.4)),  # 5
    (44.248, 5.16, None),
    (60.515, 11.92, (1.744, 44.9)),
    (-39.126, 2.5, (1.83481, 42.7)),
    (-109.767, 5.0, None),
    (0.0, 3.0, (1.5168, 64.2)),  # 10
    (0.0, 19.37, None),
    (55.742, 6.0, (1.64769, 33.8)),
    (-25.052, 1.2, (1.7725, 49.6)),
    (-173.995, 3.2, None),
    (0.0, 9.38, None),  # 15: stop
    (29.809, 7.4, (1.497, 81.6)),
    (-121.824, 1.2, (1.8061, 33.3)),
    (22.145, 9.0, (1.48749, 70.4)),
    (-35.199, 1.3, None),
    (-651.902, 1.2, (1.83481, 42.7)),  # 20
    (30.413, 7.4, (1.58913, 61.2)),
    (-100.773, 62.007502, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.088e-05, -4.936e-09, 1.22e-12),
    4: (0.0, 7.529e-06, -2.475e-09, -3.269e-11),
    22: (0.0, 5.796e-06, 2.608e-10, 0.0),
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
