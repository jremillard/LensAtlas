"""US12554178B2/example-8: telephoto lens, 22 elements, 179.93 mm, f/3.6. RayOptics 0.9.12.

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
EPD = 179.93 / 3.6
HALF_FIELD = 6.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (390.101, 7.01, (1.48749, 70.2)),  # 1
    (-109.067, 0.18, None),
    (116.523, 7.52, (1.49652, 81.8)),
    (-96.991, 1.97, (1.90063, 37.4)),
    (831.126, 0.19, None),  # 5
    (106.176, 6.64, (1.74772, 27.7)),
    (-124.914, 1.97, (1.90065, 37.3)),
    (284.827, 6.57, None),
    (56.798, 1.94, (1.82269, 41.3)),
    (43.696, 8.12, None),  # 10
    (0.0, 29.94, None),  # 11: stop
    (53.28, 5.18, (1.49657, 81.8)),
    (573.096, 0.2, None),
    (83.347, 1.66, (1.72867, 31.6)),
    (41.846, 4.81, (1.49646, 82)),  # 15
    (-192.971, 3.22, None),
    (-114.979, 1.79, (1.83247, 44.5)),
    (50.915, 2.15, None),
    (-223.379, 3.31, (1.92295, 18.9)),
    (-44.681, 1.83, (1.81604, 46.6)),  # 20
    (127.282, 8.49, None),
    (77.085, 1.94, (1.92304, 18.9)),
    (44.719, 3.4, None),
    (103.431, 5.56, (1.58313, 59.4)),
    (-48.136, 1.9, None),  # 25
    (54.356, 7.37, (1.51182, 79.1)),
    (-52.471, 6.13, None),
    (96.467, 4.64, (1.67561, 37.6)),
    (-81.492, 1.83, None),
    (-452.895, 1.96, (1.75157, 52.4)),  # 30
    (34.783, 3.03, None),
    (-129.503, 1.9, (1.58313, 59.4)),
    (1706.616, 2.0, None),
    (399.529, 1.97, (1.92299, 18.9)),
    (45.522, 5.72, None),  # 35
    (-53.165, 5.21, (1.88389, 20.4)),
    (-25.0, 3.72, (1.72881, 54.7)),
    (-859.778, 2.84, None),
    (41.728, 5.97, (1.50919, 61.2)),
    (491.906, 31.1, None),  # 40
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    25: (0.0, 2.25167e-06, -7.24813e-10, 0.0, 0.0),
    33: (0.0, 6.25777e-06, 8.45846e-09, 1.75823e-11, -8.69122e-16),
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
