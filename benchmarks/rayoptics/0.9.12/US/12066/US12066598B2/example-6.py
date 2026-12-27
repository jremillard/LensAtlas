"""US12066598B2/example-6: camera lens, 11 elements, 24.72 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 24.72 / 1.85
HALF_FIELD = 41.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (83.021, 1.5, (1.51633, 64.1)),  # 1
    (18.741, 3.88, None),
    (43.536, 1.5, (1.48749, 70.2)),
    (22.9, 10.5, None),
    (26.464, 5.0, (1.90043, 37.4)),  # 5
    (-129.459, 2.04, None),
    (-120.297, 4.88, (1.83481, 42.7)),
    (-23.035, 1.01, (1.72825, 28.5)),
    (201.055, 1.7, None),
    (0.0, 4.54, None),  # 10: stop
    (59.005, 1.51, (1.804, 46.5)),
    (1194.251, 3.16, None),
    (-19.019, 1.05, (1.85478, 24.8)),
    (38.0, 6.43, (1.58313, 59.4)),
    (-27.217, 0.15, None),  # 15
    (80.132, 5.24, (1.91082, 35.3)),
    (-43.861, 1.5, None),
    (-117.059, 2.41, (1.7725, 49.6)),
    (-49.631, 10.5, None),
    (-23.346, 1.5, (1.51742, 52.4)),  # 20
    (-53.345, 11.01, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, 1.37287e-05, 7.17992e-09, 3.79205e-10, -1.27723e-12, -3.75238e-16),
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
