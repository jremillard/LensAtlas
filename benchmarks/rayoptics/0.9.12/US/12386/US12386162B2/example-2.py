"""US12386162B2/example-2: camera lens, 14 elements, 51.6 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 51.6 / 1.85
HALF_FIELD = 22.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-39.70605, 1.8, (1.738, 32.3)),  # 1
    (68.44172, 3.469, (1.92286, 20.9)),
    (740.5507, 0.985, None),
    (-250.61896, 4.504, (1.59319, 67.9)),
    (-42.16654, 0.2, None),  # 5
    (41.73745, 0.103, (1.56093, 36.6)),
    (40.99975, 5.408, (1.83481, 42.7)),
    (-316.20679, 0.2, None),
    (36.83151, 7.628, (1.49782, 82.6)),
    (-47.01014, 1.5, (1.62004, 36.4)),  # 10
    (25.3813, 4.386, None),
    (0.0, 10.848, None),  # 12: stop
    (0.0, 3.0, None),
    (-22.68035, 1.1, (1.64769, 33.7)),
    (219.0988, 0.2, None),  # 15
    (85.95366, 4.848, (1.83481, 42.7)),
    (-48.7007, 0.1, (1.56093, 36.6)),
    (-38.65718, 2.196, None),
    (-133.55548, 6.3, (1.603, 65.4)),
    (-26.81373, 2.5, None),  # 20
    (-112.24414, 2.782, (1.90265, 35.7)),
    (-53.62057, 5.134, None),
    (-41.69274, 2.0, (1.53172, 48.8)),
    (-133.37205, 2.166, None),
    (-49.50596, 2.0, (1.60342, 38)),  # 25
    (0.0, 10.5, None),
    (0.0, 1.6, (1.5168, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -8.44128e-07, 9.38473e-10, -2.90073e-12, 6.84753e-15),
    18: (0.0, 1.66834e-05, 1.07396e-08, 3.36895e-11, -1.25245e-13),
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
# From surface 26.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
