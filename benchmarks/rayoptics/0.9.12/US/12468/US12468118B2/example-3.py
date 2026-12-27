"""US12468118B2/example-3: wide-angle lens, 13 elements, 9.315 mm, f/1.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 9.315 / 1.77
HALF_FIELD = 49.7611

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (22.9059, 1.2, (1.95375, 32.3)),  # 1
    (10.541, 2.9672, None),
    (12.4907, 2.5, (1.51602, 56.5)),
    (7.2859, 11.9012, None),
    (-14.8729, 0.8, (1.497, 81.6)),  # 5
    (73.9155, 0.01, (1.56732, 42.8)),
    (73.9155, 2.345, (2.001, 29.1)),
    (-18.5301, 2.2766, None),
    (-12.0144, 1.0, (1.497, 81.6)),
    (-17.341, 1.0, None),  # 10
    (0.0, 4.3287, None),  # 11: stop
    (15.2834, 4.083, (1.53775, 74.7)),
    (-42.6242, 0.5172, None),
    (0.0, 0.8, (1.95375, 32.3)),
    (13.2362, 0.01, (1.56732, 42.8)),  # 15
    (13.2362, 3.6765, (1.497, 81.6)),
    (-24.731, 0.9349, None),
    (106.1389, 4.0438, (1.51602, 56.5)),
    (-19.8065, 1.2, None),
    (-11.1191, 2.2681, (1.6419, 22.5)),  # 20
    (-21.6942, 3.4597, None),
    (30.8359, 3.6781, (1.48749, 70.4)),
    (-42.5934, 10.8022, None),
    (0.0, 4.2, (1.5168, 64.2)),
    (0.0, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.270512, 8.23955e-05, -1.41872e-06, 1.25669e-08, -6.48285e-11),
    4: (-0.998814, 1.52609e-04, -2.63666e-06, 7.17647e-09, -1.52969e-10),
    18: (0.0, -2.28763e-04, -4.54975e-06, 1.65888e-08, -4.77889e-10),
    19: (0.0, -8.38116e-05, -5.31109e-06, 5.08478e-08, -3.19373e-10),
    20: (0.0, 1.0264e-03, -1.11239e-05, 8.24437e-08, -1.66997e-10),
    21: (0.0, 7.73439e-04, -4.36622e-06, -1.82425e-08, 2.651e-10),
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
