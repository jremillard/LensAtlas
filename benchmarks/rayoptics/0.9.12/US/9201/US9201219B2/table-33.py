"""US9201219B2/table-33: camera lens, 10 elements, 90.2 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 90.2 / 2.85
HALF_FIELD = 21.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (752.09, 2.5, (1.744, 44.9)),  # 1
    (43.606, 12.88, None),
    (58.619, 7.49, (1.8061, 33.3)),
    (859.851, 8.85, None),
    (68.831, 7.08, (1.497, 81.6)),  # 5
    (-126.284, 9.62, None),
    (-254.859, 2.0, (1.63854, 55.5)),
    (115.686, 5.51, None),
    (0.0, 7.23, None),  # 9: stop
    (-36.167, 1.4, (1.76182, 26.6)),  # 10
    (143.88, 8.0, (1.497, 81.6)),
    (-35.608, 0.25, None),
    (63.687, 7.0, (1.8061, 40.7)),
    (-124.847, 5.68, None),
    (-887.272, 1.5, (1.59551, 39.2)),  # 15
    (50.795, 6.57, None),
    (245.346, 5.34, (1.8061, 33.3)),
    (-60.009, 4.33, None),
    (-52.174, 1.45, (1.51742, 52.2)),
    (207.658, 68.703986, None),  # 20
]

ASPHERES = {  # surface: K, A4
    14: (0.0, 1.516e-06),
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
