"""US9007703B2/example-3: camera lens, 9 elements, 45 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 45 / 2.89
HALF_FIELD = 18.456

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.8272, 3.4, (1.805181, 25.42)),  # 1
    (-1179.92, 0.8, None),
    (-155.456, 1.9, (1.698947, 30.13)),
    (16.7393, 13.0, None),
    (30.1013, 6.1, (1.743997, 44.79)),  # 5
    (-21.1253, 1.5, (1.581439, 40.75)),
    (-84.6331, 2.406, None),
    (0.0, 7.2, None),  # 8: stop
    (-21.7172, 1.4, (1.740769, 27.79)),
    (41.7635, 2.0, None),  # 10
    (-37.1989, 3.3, (1.651597, 58.55)),
    (-22.6795, 0.2, None),
    (74.3167, 3.9, (1.740999, 52.64)),
    (-32.1787, 1.102, None),
    (290.1463, 1.6, (1.772499, 49.6)),  # 15
    (25.4736, 0.8, None),
    (26.4901, 3.8, (1.548141, 45.78)),
    (-153.888, 38.5, None),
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
