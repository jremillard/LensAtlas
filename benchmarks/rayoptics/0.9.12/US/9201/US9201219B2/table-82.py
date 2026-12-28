"""US9201219B2/table-82: camera lens, 10 elements, 89.46 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 89.46 / 2.88
HALF_FIELD = 21.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1990.687, 2.1, (1.72916, 54.7)),  # 1
    (40.648, 12.41, None),
    (58.457, 6.86, (1.8045, 39.6)),
    (-340.254, 3.03, None),
    (72.046, 10.0, (1.497, 81.6)),  # 5
    (-97.152, 6.01, None),
    (-79.731, 2.0, (1.6398, 34.6)),
    (190.437, 5.09, None),
    (0.0, 6.19, None),  # 9: stop
    (-41.845, 2.0, (1.7552, 27.5)),  # 10
    (0.0, 7.12, (1.497, 81.6)),
    (-39.128, 0.74, None),
    (267.35, 5.34, (1.80101, 40.9)),
    (-74.918, 5.5, None),
    (-247.967, 2.0, (1.744, 44.9)),  # 15
    (53.884, 3.85, None),
    (67.09, 6.61, (1.8045, 39.6)),
    (-74.942, 7.78, None),
    (-66.282, 1.5, (1.60342, 38)),
    (256.52, 68.268393, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 1.13e-06, 6.034e-10),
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
