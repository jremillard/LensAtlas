"""US8873160B2/example-5: telephoto lens, 13 elements, 101.25 mm, f/4.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 101.25 / 4.39
HALF_FIELD = 6.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1850.029, 4.5, (1.68479, 30.22)),  # 1
    (-45.61, 0.1, None),
    (56.684, 3.59, (1.64657, 58.01)),
    (-239.131, 1.3, None),
    (-46.644, 1.6, (1.84666, 23.78)),  # 5
    (1439.275, 0.1, None),
    (20.917, 4.06, (1.49167, 69.75)),
    (107.01, 3.24, None),
    (137.127, 1.2, (1.72833, 45.39)),
    (14.79, 3.02, None),  # 10
    (-49.22, 1.2, (1.6446, 33.92)),
    (15.367, 3.07, (1.8559, 26.7)),
    (-124.726, 3.66, None),
    (0.0, 7.16, None),  # 14: stop
    (61.593, 2.96, (1.48846, 70.14)),  # 15
    (-36.63, 0.1, None),
    (-2774.053, 4.0, (1.66549, 57.14)),
    (-18.127, 1.2, (1.84666, 23.78)),
    (-44.282, 0.97, None),
    (63.092, 1.2, (1.71258, 55.27)),  # 20
    (17.768, 29.46, None),
    (-25.769, 1.2, (1.54244, 64.64)),
    (302855.432, 4.5, (1.6818, 30.39)),
    (-25.09, 25.18, None),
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
