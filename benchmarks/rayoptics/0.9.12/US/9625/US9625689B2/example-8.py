"""US9625689B2/example-8: camera lens, 13 elements, 28 mm, f/1.84. RayOptics 0.9.12.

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
EPD = 28 / 1.84
HALF_FIELD = 38.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (100.0, 2.4, (1.741, 52.67)),  # 1
    (25.947, 5.0, None),
    (46.077, 2.1, (1.7725, 49.6)),
    (28.597, 0.2, (1.55389, 38.09)),
    (23.872, 9.01, None),  # 5
    (87.112, 3.61, (1.90366, 31.31)),
    (18648.952, 0.2, None),
    (58.326, 3.81, (1.90366, 31.31)),
    (250.749, 4.0, None),
    (-70.091, 1.3, (1.60614, 37.9)),  # 10
    (48.211, 4.02, (1.74397, 44.85)),
    (986.837, 8.08, None),
    (0.0, 0.1, None),  # 13: stop
    (59.349, 5.59, (1.741, 52.67)),
    (-45.974, 1.3, (2.00069, 25.46)),  # 15
    (-61.044, 16.05, None),
    (-25.065, 2.5, (1.84666, 23.78)),
    (118.919, 8.0, (1.7725, 49.6)),
    (-71.765, 1.23, None),
    (-109.608, 2.93, (1.72916, 54.66)),  # 20
    (-45.839, 0.2, None),
    (-156.67, 4.67, (1.804, 46.57)),
    (-32.339, 38.195138, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.1053, -1.44211e-06, -3.86598e-09, -6.08176e-13),
    19: (2.3545, 1.14404e-05, 2.95647e-09, -8.75837e-12),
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
