"""US12669702B2/example-3: camera lens, 12 elements, 48.5 mm, f/1.45. RayOptics 0.9.12.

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
EPD = 48.5 / 1.45
HALF_FIELD = 24.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-57.015, 1.7, (1.85478, 24.8)),  # 1
    (87.168, 5.45, None),
    (117.013, 7.06, (1.90043, 37.4)),
    (-62.441, 2.07, None),
    (45.119, 4.86, (2.00069, 25.5)),  # 5
    (151.32, 0.95, None),
    (30.379, 7.86, (1.53775, 74.7)),
    (-16569.845, 1.4, (1.72047, 34.7)),
    (20.608, 7.27, None),
    (0.0, 11.98, None),  # 10: stop
    (-27.131, 5.48, (1.53775, 74.7)),
    (-15.613, 1.0, (1.62004, 36.3)),
    (-435.824, 0.07, None),
    (77.464, 8.58, (1.59522, 67.7)),
    (-35.901, 0.15, None),  # 15
    (181.874, 4.79, (1.804, 46.5)),
    (-88.705, 3.99, None),
    (-163.432, 8.81, (1.95375, 32.3)),
    (-28.024, 1.4, (1.85478, 24.8)),
    (-80.143, 10.95, None),  # 20
    (-32.474, 1.4, (1.54814, 45.8)),
    (-118.962, 11.47, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -1.81642e-06, -1.42419e-08, 4.16156e-11, -1.1577e-13),
    17: (0.0, 9.43411e-07, -1.31177e-08, 3.85556e-11, -9.80429e-14),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
