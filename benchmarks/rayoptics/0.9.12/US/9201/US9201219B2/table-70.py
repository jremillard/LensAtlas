"""US9201219B2/table-70: camera lens, 10 elements, 90.23 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 90.23 / 2.88
HALF_FIELD = 21.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (703.402, 2.5, (1.83481, 42.7)),  # 1
    (47.731, 11.46, None),
    (59.24, 7.47, (1.8061, 33.3)),
    (-1086.874, 3.02, None),
    (66.76, 11.0, (1.497, 81.6)),  # 5
    (-127.022, 6.29, None),
    (-111.96, 1.8, (1.56732, 42.8)),
    (108.311, 5.4, None),
    (0.0, 10.55, None),  # 9: stop
    (-31.687, 2.0, (1.69895, 30)),  # 10
    (159.164, 8.64, (1.497, 81.6)),
    (-31.846, 0.25, None),
    (66.774, 4.96, (1.80139, 45.5)),
    (-154.236, 5.5, None),
    (292.195, 1.65, (1.69895, 30)),  # 15
    (52.984, 4.05, None),
    (117.847, 5.3, (1.80518, 25.5)),
    (-70.243, 4.89, None),
    (-59.221, 1.65, (1.6398, 34.6)),
    (142.919, 68.913713, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 1.254e-06, -2.444e-11),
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
