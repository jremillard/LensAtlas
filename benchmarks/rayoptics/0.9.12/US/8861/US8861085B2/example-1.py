"""US8861085B2/example-1: camera lens, 9 elements, 28.5 mm, f/2.86. RayOptics 0.9.12.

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
EPD = 28.5 / 2.86
HALF_FIELD = 37.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (73.071, 2.86, (1.48749, 70.2)),  # 1
    (158.1, 0.2, None),
    (43.719, 1.5, (1.62041, 60.3)),
    (21.265, 4.81, None),
    (94.052, 1.5, (1.51633, 64.1)),  # 5
    (18.646, 13.04, None),
    (26.888, 5.05, (1.834, 37.2)),
    (-27.438, 1.6, (1.72151, 29.2)),
    (155.342, 3.59, None),
    (371.856, 2.01, (1.72916, 54.7)),  # 10
    (-174.698, 1.8, None),
    (0.0, 6.0, None),  # 12: stop
    (-15.255, 2.25, (1.7552, 27.5)),
    (-154.557, 3.42, (1.6516, 58.5)),
    (-19.143, 0.2, None),  # 15
    (-144.933, 3.21, (1.58313, 59.4)),
    (-22.756, 38.04, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -2.36449e-05, -4.91702e-09, -1.28509e-10),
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
