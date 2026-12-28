"""US11493730B2/example-2: camera lens, 13 elements, 35 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 35 / 1.8
HALF_FIELD = 31.72

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (49.196, 1.8, (1.59522, 67.7)),  # 1
    (22.598, 6.79, None),
    (36.936, 7.0, (1.71736, 29.5)),
    (-105.598, 0.1, None),
    (-163.462, 1.5, (1.58913, 61.1)),  # 5
    (41.804, 10.04, None),
    (-25.042, 1.2, (1.74, 28.3)),
    (41.533, 4.77, (2.001, 29.1)),
    (-37.002, 0.1, None),
    (-2564.103, 1.2, (1.84666, 23.8)),  # 10
    (25.094, 5.41, (1.60311, 60.6)),
    (-53.469, 1.63, None),
    (0.0, 10.73, None),  # 13: stop
    (35.224, 8.0, (1.7725, 49.6)),
    (-156.614, 0.5, None),  # 15
    (-181.956, 4.62, (1.58144, 40.8)),
    (26.518, 2.18, None),
    (43.683, 4.34, (2.001, 29.1)),
    (-96.021, 0.1, None),
    (100.263, 1.2, (1.78472, 25.7)),  # 20
    (31.346, 0.49, None),
    (35.404, 3.55, (1.43875, 94.7)),
    (424.174, 6.23, None),
    (-42.973, 1.5, (1.854, 40.4)),
    (-231.103, 15.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 4.0632e-06, 5.9288e-09, 2.10954e-11),
    24: (0.0, -1.10703e-05, -6.10583e-09, -8.7289e-12),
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
