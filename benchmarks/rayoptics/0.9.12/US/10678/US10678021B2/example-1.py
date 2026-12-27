"""US10678021B2/example-1: miniature camera lens, 6 elements, 5.57 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.57 / 1.85
HALF_FIELD = 38.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.695, None),  # 1: stop
    (1.8498, 0.8998, (1.544, 55.86)),
    (11.5184, 0.064, None),
    (12.2479, 0.272, (1.661, 20.37)),
    (3.971, 0.5502, None),  # 5
    (154.0651, 0.314, (1.661, 20.37)),
    (-199.7972, 0.1754, None),
    (-4.8959, 0.6914, (1.535, 55.66)),
    (-3.3581, 0.5903, None),
    (11.6768, 0.5199, (1.661, 20.37)),  # 10
    (36.9238, 0.351, None),
    (14.2736, 0.5696, (1.535, 55.66)),
    (2.2692, 0.129, None),
    (0.0, 0.11, (1.515, 57)),
    (0.0, 0.945, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -6.559581e-04, 6.442845e-03, -4.40857e-03, 1.764813e-03, -3.511485e-04, 2.50999e-04, -9.457196e-05, 0.0, 0.0),
    3: (0.0, 2.559e-02, -9.383953e-02, 1.662446e-01, -1.59396e-01, 8.605984e-02, -2.443979e-02, 2.829188e-03, 0.0, 0.0),
    4: (0.0, 2.284504e-02, -5.529928e-02, 1.047506e-01, -9.850767e-02, 5.22697e-02, -1.411061e-02, 1.565588e-03, 0.0, 0.0),
    5: (0.0, 2.682232e-02, -4.032163e-04, 2.178822e-02, -3.805573e-02, 6.428401e-02, -5.239218e-02, 1.777256e-02, 0.0, 0.0),
    6: (0.0, -4.172539e-02, -8.424975e-02, 1.023932e-01, -6.369973e-02, -1.820655e-02, 4.003634e-02, -1.210243e-02, 0.0, 0.0),
    7: (0.0, -3.027155e-02, -8.717156e-02, 1.018458e-01, -6.930064e-02, 2.755993e-02, -3.313245e-03, -3.868398e-04, 0.0, 0.0),
    8: (0.0, 1.039403e-02, -5.50997e-02, 4.845284e-02, 1.374759e-02, -3.091849e-02, 1.54168e-02, -3.733299e-03, 4.560274e-04, -2.251891e-05),
    9: (-4.4, -1.50598e-02, -3.348522e-02, 4.15951e-02, -1.551296e-02, 2.268646e-03, 1.06662e-05, -3.852843e-05, 3.398593e-06, -6.292081e-08),
    10: (0.0, 3.853971e-02, -9.895048e-02, 6.227574e-02, -2.326417e-02, 5.700107e-03, -9.581516e-04, 1.025728e-04, -5.286202e-06, 3.802779e-08),
    11: (0.0, 7.933503e-02, -1.122584e-01, 6.251712e-02, -2.13062e-02, 4.797404e-03, -7.250518e-04, 7.094787e-05, -4.042592e-06, 1.012336e-07),
    12: (0.0, -1.001545e-01, 2.612098e-02, -3.505904e-03, 2.777474e-04, -1.172069e-05, 1.105851e-07, 9.585782e-09, -2.620563e-10, -2.121172e-13),
    13: (-11.30349, -6.446041e-02, 1.846708e-02, -2.62724e-03, -4.185365e-05, 7.376613e-05, -1.159327e-05, 8.743948e-07, -3.335456e-08, 5.148077e-10),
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
