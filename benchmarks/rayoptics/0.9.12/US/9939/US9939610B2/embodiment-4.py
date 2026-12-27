"""US9939610B2/embodiment-4: wide-angle lens, 5 elements, 1.963 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.963 / 2.04
HALF_FIELD = 72.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.6, (1.5168, 64.2)),  # 1
    (3.6912, 0.83, None),
    (3.5217, 0.7, (1.5336, 56.2)),
    (1.3395, 1.7089, None),
    (33.8642, 1.5269, (2.1478, 17.3)),  # 5
    (-8.2246, 0.05, None),
    (0.0, 0.1, None),  # 7: stop
    (3.2462, 0.7, (1.6345, 23.9)),
    (0.8136, 2.467, (1.5336, 56.2)),
    (-2.2971, 3.161, None),  # 10
    (0.0, 0.3, (1.5168, 64.1)),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.14487, -8.6724e-03, -8.49187e-04, 7.91269e-05, 0.0, 0.0),
    4: (-0.629566, -7.68335e-03, -2.76426e-03, -1.23578e-03, 0.0, 0.0),
    8: (-4.59735, -6.00827e-03, 7.30991e-03, -6.11575e-03, 2.07527e-03, 0.0),
    9: (-0.814371, -1.00995e-01, -4.57734e-02, 5.14734e-02, -2.69037e-02, 5.08193e-03),
    10: (-3.36131, -1.50857e-02, 1.89832e-03, 4.32143e-04, 1.2288e-05, -4.31757e-06),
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
