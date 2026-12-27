"""US12800889B2/example-3: camera lens, 13 elements, 87.5 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 87.5 / 1.86
HALF_FIELD = 21.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (56.682, 6.478, (1.84666, 23.8)),  # 1
    (318.773, 0.2, None),
    (50.234, 8.612, (1.59319, 67.9)),
    (-271.667, 1.2, (1.854779, 24.8)),
    (37.409, 4.817, None),  # 5
    (44.054, 6.278, (1.49782, 82.6)),
    (-2142.172, 2.737, None),
    (-369.42, 3.507, (1.92286, 20.9)),
    (-52.787, 1.1, (1.77047, 29.7)),
    (67.323, 12.555, None),  # 10
    (0.0, 4.854, None),  # 11: stop
    (-34.128, 1.1, (1.72342, 38)),
    (306.831, 0.2, None),
    (92.9, 6.152, (1.83481, 42.7)),
    (-56.452, 4.41, None),  # 15
    (875.397, 9.115, (1.69343, 53.3)),
    (-26.311, 1.1, (1.85026, 32.4)),
    (-44.283, 17.472, None),
    (-132.378, 3.586, (1.84666, 23.8)),
    (-50.802, 1.6, (1.58887, 61.1)),  # 20
    (-371.956, 8.299, None),
    (-29.395, 1.6, (1.6935, 53.2)),
    (-86.978, 9.250677, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -4.22271e-06, -3.12823e-10, -1.96537e-12, 2.59367e-15),
    21: (0.0, -6.06022e-06, -5.54411e-09, -1.79582e-12, -6.81506e-15),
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
