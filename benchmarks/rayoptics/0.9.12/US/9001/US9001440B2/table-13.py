"""US9001440B2/table-13: camera lens, 10 elements, 55 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 55 / 2.9
HALF_FIELD = 21.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-81.299, 1.5, (1.7725, 49.6)),  # 1
    (27.396, 2.86, None),
    (34.199, 5.93, (1.816, 46.6)),
    (-58.425, 0.85, None),
    (32.187, 11.94, (1.59282, 68.6)),  # 5
    (-20.59, 1.2, (1.51823, 59)),
    (34.747, 4.0, None),
    (0.0, 2.17, None),  # 8: stop
    (-18.484, 1.2, (1.6727, 32.2)),
    (50.94, 3.85, (1.497, 81.6)),  # 10
    (-40.406, 0.2, None),
    (125.989, 3.33, (1.7725, 49.6)),
    (-27.185, 2.8, None),
    (149.524, 1.2, (1.48749, 70.4)),
    (34.408, 4.98, None),  # 15
    (-207.621, 3.73, (1.80518, 25.5)),
    (-31.184, 1.34, None),
    (-27.722, 1.2, (1.80518, 25.5)),
    (-78.969, 36.004171, None),
]

ASPHERES = {  # surface: K, A4, A6
    13: (0.0, 8.295e-06, 1.541e-08),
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
