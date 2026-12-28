"""US11703666B2/embodiment-6: wide-angle lens, 6 elements, 5.33 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 5.33 / 1.6
HALF_FIELD = 59.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.19, 1.24, (1.8513, 40.1)),  # 1
    (2.996, 3.257, None),
    (-21.075, 4.8, (1.6129, 37.01)),
    (-10.369, 3.025, None),
    (0.0, 1.283, None),  # 5: stop
    (15.349, 4.35, (1.592, 67.02)),
    (-9.148, 0.414, None),
    (21.443, 4.69, (1.603, 65.46)),
    (-9.19, 0.15, None),
    (-9.349, 0.7, (1.7618, 26.61)),  # 10
    (7.758, 0.357, None),
    (8.599, 4.27, (1.7292, 54.67)),
    (-68.349, 1.0, None),
    (0.0, 0.9, (1.5163, 64.15)),
    (0.0, 3.146, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.0375, -4.5404e-03, 1.8782e-04, -4.3223e-06, 4.2152e-08),
    2: (-2.9909, 2.5856e-03, -2.9708e-04, 2.5203e-05, -7.3918e-07),
    6: (0.0, -2.4765e-04, -2.7521e-06, -4.5816e-08, -3.0895e-09),
    7: (0.0, 1.5283e-04, 8.7627e-07, -1.768e-07, 2.5664e-09),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
