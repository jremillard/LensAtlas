"""US9201219B2/table-13: camera lens, 11 elements, 90.12 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 90.12 / 2.85
HALF_FIELD = 21.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (313.004, 2.0, (1.83481, 42.7)),  # 1
    (42.89, 11.7, None),
    (56.534, 7.54, (1.8061, 33.3)),
    (1344.027, 5.18, None),
    (70.142, 7.26, (1.497, 81.6)),  # 5
    (-126.482, 7.85, None),
    (-253.61, 1.45, (1.6398, 34.6)),
    (33.519, 4.75, (1.80518, 25.5)),
    (74.839, 6.13, None),
    (0.0, 6.64, None),  # 10: stop
    (-38.315, 1.4, (1.72825, 28.3)),
    (58.634, 9.66, (1.497, 81.6)),
    (-35.914, 0.75, None),
    (58.416, 7.25, (1.8061, 40.7)),
    (-183.734, 5.68, None),  # 15
    (2478.431, 1.55, (1.6398, 34.6)),
    (49.802, 4.9, None),
    (126.215, 5.57, (1.8061, 33.3)),
    (-69.406, 4.08, None),
    (-65.521, 1.45, (1.56883, 56)),  # 20
    (146.337, 69.091167, None),
]

ASPHERES = {  # surface: K, A4
    15: (0.0, 1.173e-06),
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
