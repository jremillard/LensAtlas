"""US10866390B2/table-2: camera lens, 13 elements, 83 mm, f/1.24. RayOptics 0.9.12.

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
EPD = 83 / 1.24
HALF_FIELD = 14.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (86.121, 5.53, (1.6968, 55.5)),  # 1
    (121.753, 0.3, None),
    (49.386, 12.6, (1.497, 81.5)),
    (109.809, 0.3, None),
    (39.228, 13.13, (1.497, 81.5)),  # 5
    (219.136, 0.5, None),
    (71.446, 2.5, (1.72047, 34.7)),
    (26.788, 16.94, None),
    (0.0, 9.33, None),  # 9: stop
    (-66.103, 1.6, (1.66565, 35.6)),  # 10
    (41.594, 1.0, (1.60401, 24.2)),
    (53.417, 10.3, (1.83481, 42.7)),
    (-52.889, 1.22, None),
    (-39.176, 1.6, (1.5927, 35.3)),
    (77.248, 9.71, (1.90043, 37.4)),  # 15
    (-66.143, 1.5, None),
    (128.257, 9.81, (1.804, 46.5)),
    (-33.289, 2.0, (1.6727, 32.1)),
    (-162.603, 0.36, None),
    (-484.864, 2.0, (1.48749, 70.2)),  # 20
    (130.368, 5.08, None),
    (-45.257, 3.0, (1.90043, 37.4)),
    (-166.614, 13.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -1.91492e-06, -2.80846e-10, 1.97914e-13),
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
