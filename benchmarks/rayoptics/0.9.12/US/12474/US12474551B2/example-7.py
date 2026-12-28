"""US12474551B2/example-7: camera lens, 10 elements, 30.286 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 30.286 / 2.9
HALF_FIELD = 24.94

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (270.32934, 1.0, (1.51633, 64.06)),  # 1
    (11.64736, 1.472, None),
    (259.73884, 0.962, (1.51633, 64.14)),
    (15.02073, 0.5, None),
    (17.40981, 6.0, (1.95375, 32.32)),  # 5
    (439.01859, 3.0, None),
    (0.0, 4.2, None),  # 7: stop
    (24.01356, 5.0, (1.497, 81.54)),
    (-30.58816, 2.361, None),
    (-15.26252, 3.739, (1.77047, 29.74)),  # 10
    (25.53316, 5.804, (1.497, 81.54)),
    (-19.82076, 0.5, None),
    (37.56274, 5.314, (1.6935, 53.18)),
    (-20.10107, 1.5, None),
    (1987.6697, 1.743, (1.98613, 16.48)),  # 15
    (-56.37373, 1.281, None),
    (-46.05653, 0.85, (1.88202, 37.22)),
    (18.72967, 13.937, None),
    (52.7598, 4.986, (1.53996, 59.73)),
    (-50.23753, 21.487, None),  # 20
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.09, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -3.6249366e-05, 2.3602117e-06, -1.131402e-07, 4.546569e-09, -1.292212e-10, 2.0127899e-12, -1.2572214e-14),
    2: (0.0, -9.6618862e-05, 8.9697789e-08, -3.7881533e-09, 4.8346527e-09, -3.5592836e-10, 9.1096922e-12, -8.0432873e-14),
    13: (0.0, -3.6111665e-05, -2.8786739e-07, 5.4285549e-09, -1.3065874e-10, 3.549085e-13, 1.1583824e-14, -1.3689382e-16),
    14: (0.0, 3.7560682e-06, -1.6483e-07, 5.3914712e-10, -2.7276202e-11, -3.9255839e-13, 8.8726309e-15, -6.9845257e-17),
    17: (0.0, 1.5772593e-05, -2.0595856e-07, -2.3497775e-10, 5.4091083e-12, -1.2628348e-13, 7.337935e-15, -6.4713887e-17),
    18: (0.0, 1.0359306e-05, -2.0779291e-07, -1.3049778e-09, 8.9718792e-13, 3.4758596e-13, 1.4631674e-15, -4.4604539e-17),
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
