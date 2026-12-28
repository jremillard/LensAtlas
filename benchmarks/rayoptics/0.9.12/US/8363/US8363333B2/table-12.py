"""US8363333B2/table-12: camera lens, 13 elements, 91.9 mm, f/2.9. RayOptics 0.9.12.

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
EPD = 91.9 / 2.9
HALF_FIELD = 20.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (58.538, 4.1, (1.7859, 44.2)),  # 1
    (35.594, 0.2, (1.52972, 42.7)),
    (33.72, 13.488, None),
    (208.24, 6.492, (1.72916, 54.7)),
    (-129.319, 0.1, None),  # 5
    (67.597, 5.067, (1.60311, 60.7)),
    (284.751, 4.0, None),
    (247.385, 1.9, (1.58636, 60.9)),
    (38.19, 11.642, None),
    (-46.784, 3.5, (1.70154, 41.2)),  # 10
    (50.798, 12.0, (1.83481, 42.7)),
    (-48.366, 16.732, None),
    (0.0, 29.388, None),  # 13: stop
    (184.388, 5.106, (1.497, 81.6)),
    (-70.955, 0.1, None),  # 15
    (69.827, 7.101, (1.60311, 60.7)),
    (-66.871, 3.109, (1.84666, 23.8)),
    (-1195.434, 2.5, None),
    (237.947, 1.9, (1.72342, 38)),
    (43.093, 3.074, None),  # 20
    (188.099, 1.9, (1.6516, 58.4)),
    (52.498, 2.003, None),
    (51.712, 4.796, (1.80518, 25.5)),
    (199.918, 68.529043, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.228e-07, -9.532e-11, 4.014e-13, -3.39e-16),
    8: (0.0, 7.363e-07, 3.207e-10, 8.214e-13, 0.0),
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
