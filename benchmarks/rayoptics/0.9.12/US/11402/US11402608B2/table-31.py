"""US11402608B2/table-31: camera lens, 12 elements, 82.88 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 82.88 / 1.45
HALF_FIELD = 14.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-108.304, 2.7, (1.6134, 44.3)),  # 1
    (103.832, 0.95, None),
    (104.469, 11.5, (1.8919, 37.1)),
    (-320.78, 2.7, None),
    (-190.064, 2.0, (1.6134, 44.3)),  # 5
    (106.668, 11.99, (1.43875, 95)),
    (-146.964, 0.5, None),
    (102.493, 9.6, (1.43875, 95)),
    (-272.102, 21.9, None),
    (52.311, 6.03, (1.8707, 40.7)),  # 10
    (100.068, 0.98, None),
    (31.768, 10.68, (1.43875, 95)),
    (124.059, 1.31, None),
    (111.227, 2.0, (1.65412, 39.7)),
    (22.49, 9.45, None),  # 15
    (0.0, 6.2, None),  # 16: stop
    (-35.054, 1.6, (1.64769, 33.8)),
    (40.846, 11.57, (1.8707, 40.7)),
    (-39.317, 1.6, (1.5927, 35.3)),
    (-87.219, 1.47, None),  # 20
    (1412.475, 3.41, (1.7645, 49.1)),
    (-102.648, 37.87, None),
    (0.0, 2.0, (1.51633, 64.1)),
    (0.0, 0.500814, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -3.453e-07, 5.443e-10, -1.265e-11, 0.0),
    22: (0.0, 1.248e-06, -2.408e-09, -6.832e-13, -1.549e-14),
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
