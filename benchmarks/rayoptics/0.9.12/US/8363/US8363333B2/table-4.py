"""US8363333B2/table-4: camera lens, 14 elements, 87.8 mm, f/2.9. RayOptics 0.9.12.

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
    (60.691, 2.8, (1.83481, 42.7)),  # 1
    (34.055, 0.2, (1.52972, 42.7)),
    (34.313, 11.74, None),
    (392.42, 4.85, (1.72916, 54.7)),
    (-142.5, 3.94, None),  # 5
    (79.022, 5.74, (1.60311, 60.7)),
    (-369.6, 5.04, None),
    (-3173.773, 1.8, (1.56384, 60.8)),
    (43.0, 8.29, None),
    (-46.311, 2.5, (1.70154, 41.2)),  # 10
    (46.311, 12.26, (1.83481, 42.7)),
    (-46.311, 17.3, None),
    (0.0, 31.32, None),  # 13: stop
    (181.168, 5.17, (1.497, 81.6)),
    (-71.4, 0.1, None),  # 15
    (71.4, 6.69, (1.58913, 61.2)),
    (-71.4, 2.59, (1.84666, 23.8)),
    (-2264.952, 2.5, None),
    (104.493, 0.2, (1.52972, 42.7)),
    (78.389, 1.9, (1.72342, 38)),  # 20
    (41.3, 3.31, None),
    (200.336, 1.9, (1.60311, 60.7)),
    (50.922, 1.83, None),
    (47.859, 4.0, (1.80518, 25.5)),
    (98.79, 67.962908, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 4.167e-07, -6.2e-11, -2.212e-13),
    19: (0.0, -4.069e-07, 3.096e-10, -9.349e-13),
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
