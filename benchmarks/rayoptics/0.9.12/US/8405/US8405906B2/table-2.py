"""US8405906B2/table-2: camera lens, 18 elements, 71.4 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 71.4 / 2.9
HALF_FIELD = 17.36

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (135.1468, 2.2, (1.84666, 23.78)),  # 1
    (84.9511, 10.0, (1.58913, 61.16)),
    (-813.1564, 0.2, None),
    (113.3913, 7.0, (1.5186, 69.98)),
    (743.8242, 5.92, None),  # 5
    (-2245.4292, 2.0, (1.816, 46.62)),
    (56.2633, 8.71, None),
    (-61.9401, 2.0, (1.7432, 49.31)),
    (54.9894, 6.58, (1.84666, 23.78)),
    (-499.2235, 45.4, None),  # 10
    (-368.4063, 3.0, (1.84666, 23.78)),
    (-191.2623, 0.1, None),
    (140.9456, 8.53, (1.49782, 82.52)),
    (-47.6116, 2.0, (1.71736, 29.52)),
    (-86.4134, 29.97, None),  # 15
    (0.0, 1.0, None),  # 16: stop
    (59.0174, 6.31, (1.62299, 58.22)),
    (-140.9788, 2.0, (1.69895, 30.13)),
    (-1550.1599, 7.11, None),
    (42.678, 5.82, (1.49782, 82.52)),  # 20
    (255.8094, 4.21, None),
    (-249.8902, 7.0, (1.84666, 23.78)),
    (-54.1617, 2.0, (1.6228, 57.03)),
    (39.8633, 4.72, None),
    (-101.2003, 2.0, (1.84666, 23.78)),  # 25
    (47.6125, 3.8, None),
    (257.6495, 4.2, (1.61293, 36.96)),
    (-53.9609, 0.1, None),
    (53.2999, 2.0, (1.49782, 82.52)),
    (46.7243, 24.04, None),  # 30
    (51.0023, 7.56, (1.49782, 82.52)),
    (-500.0, 42.0895, None),
]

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
