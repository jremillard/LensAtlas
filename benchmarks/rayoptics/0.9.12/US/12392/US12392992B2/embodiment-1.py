"""US12392992B2/embodiment-1: wide-angle lens, 7 elements, 4.893 mm, f/1.63. RayOptics 0.9.12.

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
EPD = 4.893 / 1.63
HALF_FIELD = 64.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.3754, 1.3259, (1.81055, 41.1)),  # 1
    (2.2547, 2.6719, None),
    (-5.5191, 3.4034, (1.81055, 41.1)),
    (-5.9294, 0.6098, None),
    (0.0, 0.5005, None),  # 5: stop
    (24.0365, 3.8309, (1.61997, 63.9)),
    (-8.9602, 1.4071, None),
    (26.156, 3.7359, (1.618, 63.4)),
    (-6.1741, 0.005, (1.56732, 42.8)),
    (-6.1741, 0.6, (1.92286, 20.9)),  # 10
    (-24.8089, 0.3, None),
    (28.4077, 2.8029, (1.58913, 61.3)),
    (-14.72, 4.784227, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.148365, -5.11309e-03, -1.57488e-04, 1.70729e-05, -5.38841e-07),
    2: (-2.49327, 1.12935e-02, -2.12019e-03, 2.29147e-04, -8.07885e-06),
    3: (-0.199929, -1.78686e-03, -7.58569e-05, -5.95402e-07, -8.54962e-07),
    4: (0.0, -1.08476e-04, -4.76612e-06, 2.43399e-07, -1.53701e-08),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
