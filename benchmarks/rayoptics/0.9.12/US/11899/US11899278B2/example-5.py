"""US11899278B2/example-5: telephoto lens, 15 elements, 131.012 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 131.012 / 1.85
HALF_FIELD = 9.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (118.4087, 9.0616, (1.618, 63.4)),  # 1
    (378.6408, 0.2, None),
    (66.6896, 11.8039, (1.437, 95.1)),
    (150.1638, 0.2, None),
    (55.9219, 16.8902, (1.437, 95.1)),  # 5
    (-13960.0, 0.1, None),
    (2000.0, 2.0, (1.85025, 30.05)),
    (62.1396, 0.8594, None),
    (63.5502, 8.8238, (1.59201, 67.02)),
    (-2516.5692, 2.7366, None),  # 10
    (475.7445, 4.0214, (1.92286, 20.88)),
    (-183.8657, 2.0, (1.58313, 59.46)),
    (40.9992, 2.1728, None),
    (59.0861, 2.0, (1.738, 32.26)),
    (40.5212, 18.1957, None),  # 15
    (253.3959, 2.4104, (2.001, 29.13)),
    (788.0514, 2.1892, None),
    (0.0, 3.0, None),  # 18: stop
    (97.7034, 2.834, (1.58313, 59.46)),
    (-576.18, 16.4824, None),  # 20
    (84.0852, 3.2422, (1.6134, 44.27)),
    (-189.1276, 2.6813, None),
    (-46.1804, 2.0, (1.48749, 70.44)),
    (-55.8562, 3.0, None),
    (-139.8697, 3.7676, (2.001, 29.13)),  # 25
    (-38.5364, 1.0, (1.78472, 25.72)),
    (-262.3875, 2.5027, None),
    (-52.1488, 2.0, (1.95375, 32.32)),
    (-346.3064, 18.3247, None),
    (0.0, 2.5, (1.5168, 64.2)),  # 30
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.355522e-06, -6.081737e-10, 5.026018e-13, -2.645571e-16),
    19: (0.0, 2.72926e-06, 5.037576e-10, 1.695613e-12, -1.855679e-15),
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
