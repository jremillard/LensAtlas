"""US9625688B2/embodiment-1: camera lens, 10 elements, 34.49 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 34.49 / 2.05
HALF_FIELD = 32.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (107.841, 2.0, (1.48749, 70.2)),  # 1
    (36.325, 3.37, None),
    (60.9, 4.53, (1.7725, 49.6)),
    (253.393, 9.91, None),
    (478.362, 1.5, (1.58144, 40.8)),  # 5
    (19.063, 9.05, None),
    (32.422, 4.55, (1.883, 40.8)),
    (-98.623, 3.98, None),
    (-54.46, 3.64, (1.883, 40.8)),
    (-20.463, 1.0, (1.61293, 37)),  # 10
    (63.422, 3.24, None),
    (0.0, 2.68, None),  # 12: stop
    (69.18, 2.29, (1.6968, 55.5)),
    (-128.073, 5.46, None),
    (-15.746, 0.95, (1.738, 32.3)),  # 15
    (-131.434, 4.37, (1.59522, 67.7)),
    (-18.862, 0.2, None),
    (-91.82, 3.48, (1.58313, 59.4)),
    (-23.365, 38.300742, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, -1.49529e-05, 4.91763e-09, -4.11063e-11),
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
