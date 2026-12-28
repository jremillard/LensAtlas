"""US8422143B2/embodiment-4: wide-angle lens, 15 elements, 25.67 mm, f/4.1. RayOptics 0.9.12.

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
EPD = 25.67 / 4.1
HALF_FIELD = 54.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (62.443, 3.0, (1.83481, 42.7)),  # 1
    (28.278, 15.06, None),
    (55.215, 3.3, (1.7725, 49.6)),
    (37.141, 0.2, (1.52972, 42.7)),
    (26.856, 6.88, None),  # 5
    (37.116, 2.8, (1.58913, 61.2)),
    (24.641, 0.2, (1.52972, 42.7)),
    (25.017, 13.1, None),
    (-86.709, 14.18, (1.80459, 46.5)),
    (-24.67, 2.5, (1.834, 37.3)),  # 10
    (0.0, 7.05, (1.73596, 43)),
    (-41.739, 5.6, None),
    (0.0, 3.0, (1.90366, 31.3)),
    (0.0, 19.0, None),
    (46.534, 5.16, (1.69181, 30.5)),  # 15
    (-26.627, 3.5, (1.69306, 48.4)),
    (93.069, 2.0, None),
    (0.0, 10.27, None),  # 18: stop
    (26.36, 6.44, (1.4586, 90.2)),
    (-67.028, 1.5, (1.8061, 33.3)),  # 20
    (21.733, 7.27, (1.48749, 70.4)),
    (-31.808, 0.3, None),
    (-841.652, 1.5, (1.83481, 42.7)),
    (28.353, 5.78, (1.58913, 61.2)),
    (-94.711, 60.461018, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -2.548e-05, 2.528e-08, -1.908e-11),
    8: (0.0, 1.846e-05, -3.342e-08, -4.296e-11),
    25: (0.0, 6.347e-06, -3.052e-10, 0.0),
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
