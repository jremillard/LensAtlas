"""US8363333B2/table-1: camera lens, 13 elements, 87.8 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 87.8 / 2.9
HALF_FIELD = 21.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.123, 2.8, (1.83481, 42.7)),  # 1
    (32.887, 0.2, (1.52972, 42.7)),
    (33.171, 15.376, None),
    (699.593, 4.885, (1.72916, 54.7)),
    (-111.36, 0.598, None),  # 5
    (64.628, 5.547, (1.60311, 60.7)),
    (712.985, 4.0, None),
    (5081.191, 1.8, (1.56384, 60.8)),
    (41.787, 8.561, None),
    (-46.495, 2.864, (1.70154, 41.2)),  # 10
    (46.802, 12.662, (1.83481, 42.7)),
    (-47.158, 16.653, None),
    (0.0, 30.475, None),  # 13: stop
    (227.574, 5.068, (1.497, 81.6)),
    (-69.143, 0.1, None),  # 15
    (71.76, 6.853, (1.58913, 61.2)),
    (-66.74, 3.588, (1.84666, 23.8)),
    (-825.523, 2.5, None),
    (209.91, 2.579, (1.72342, 38)),
    (44.996, 2.602, None),  # 20
    (130.425, 1.9, (1.60311, 60.7)),
    (49.011, 2.134, None),
    (50.187, 4.266, (1.80518, 25.5)),
    (132.716, 67.930463, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 3.35e-07, 1.236e-11, -2.339e-13),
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
