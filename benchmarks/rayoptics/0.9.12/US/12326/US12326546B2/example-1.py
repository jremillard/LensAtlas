"""US12326546B2/example-1: wide-angle lens, 17 elements, 18.959 mm, f/2. RayOptics 0.9.12.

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
EPD = 18.959 / 2
HALF_FIELD = 48.7651

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (48.0299, 3.9026, (1.48749, 70.4)),  # 1
    (90.0793, 0.2, None),
    (31.9756, 1.0, (1.90043, 37.4)),
    (13.55, 6.7991, None),
    (41.4826, 0.8, (1.497, 81.6)),  # 5
    (18.6399, 4.4408, None),
    (120.7997, 1.0, (1.59282, 68.6)),
    (35.1437, 3.4125, None),
    (499.2054, 7.8, (1.95375, 32.3)),
    (-33.6069, 3.4502, None),  # 10
    (-11.3322, 2.7, (1.58699, 59.5)),
    (-16.3463, 1.0, None),
    (0.0, 2.6, None),  # 13: stop
    (41.5436, 11.0102, (1.56732, 42.8)),
    (-33.2295, 1.2637, None),  # 15
    (133.8122, 0.9, (1.90366, 31.3)),
    (16.4159, 0.01, (1.56732, 42.8)),
    (16.4159, 7.9973, (1.55032, 75.5)),
    (-47.2077, 6.2095, None),
    (163.1193, 6.6596, (1.55332, 71.7)),  # 20
    (-26.0283, 1.8, None),
    (729.2344, 4.0336, (1.86966, 20)),
    (-42.4102, 0.01, (1.56732, 42.8)),
    (-42.4102, 1.2, (1.68948, 31)),
    (28.6912, 6.5896, None),  # 25
    (72.1809, 6.4601, (1.497, 81.6)),
    (-34.3506, 0.01, (1.56732, 42.8)),
    (-34.3506, 1.0, (1.92286, 20.9)),
    (-98.3044, 16.728879, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.745363, 1.9743e-04, -3.68772e-07, 8.10452e-10, 0.0),
    12: (-0.230226, 1.69146e-04, -1.82702e-07, 2.57163e-10, 6.84747e-13),
    20: (0.0, -1.56398e-06, -1.92797e-08, -2.50221e-10, 6.56774e-13),
    21: (0.0, 1.56292e-05, -1.22398e-07, 2.23585e-10, -5.01208e-13),
    25: (0.0, -6.57382e-06, 1.01928e-07, -2.92812e-10, 2.78089e-13),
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
