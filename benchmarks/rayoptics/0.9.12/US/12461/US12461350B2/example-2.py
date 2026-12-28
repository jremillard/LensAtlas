"""US12461350B2/example-2: camera lens, 15 elements, 51.6 mm, f/1.24. RayOptics 0.9.12.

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
EPD = 51.6 / 1.24
HALF_FIELD = 22.583

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (61.8623, 5.211, (2.001, 29.13)),  # 1
    (138.271, 1.8, (1.55298, 55.07)),
    (35.2147, 14.204, None),
    (-56.4164, 1.8, (1.64769, 33.72)),
    (42.2627, 9.885, (1.63714, 56.86)),  # 5
    (-269.5616, 0.5, None),
    (69.2733, 9.599, (1.95375, 32.32)),
    (-96.1459, 0.5, None),
    (133.428, 8.609, (1.59319, 67.9)),
    (-53.5018, 1.8, (1.64769, 33.72)),  # 10
    (58.9696, 6.145, None),
    (0.0, 11.577, None),  # 12: stop
    (-37.1909, 1.8, (1.673, 38.26)),
    (39.918, 10.952, (1.59319, 67.9)),
    (-61.784, 0.5, None),  # 15
    (123.2846, 5.659, (1.618, 63.34)),
    (-134.7233, 0.5, None),
    (65.627, 8.008, (1.95375, 32.32)),
    (-76.1216, 0.502, None),
    (-335.5834, 4.088, (1.59319, 67.9)),  # 20
    (-70.6496, 1.8, (1.6727, 32.18)),
    (38.455, 4.442, None),
    (140.9519, 6.914, (2.001, 29.13)),
    (-53.718, 10.0, (1.80301, 25.53)),
    (100.0, 17.712249, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 1.16792e-06, -2.18663e-10, -1.78234e-14, 4.83434e-17, 0.0),
    19: (0.0, 2.78589e-06, -1.06124e-09, 2.54341e-14, 3.50151e-16, 0.0),
    25: (0.0, 2.6143e-06, 3.09967e-10, 1.07675e-11, -2.35294e-14, 2.6436e-17),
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
