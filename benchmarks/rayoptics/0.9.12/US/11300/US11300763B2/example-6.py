"""US11300763B2/example-6: telephoto lens, 21 elements, 584.73 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 584.73 / 4.12
HALF_FIELD = 2.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (285.093, 12.55, (1.59349, 67)),  # 1
    (-1479.042, 190.55, None),
    (69.072, 11.87, (1.43387, 95.1)),
    (685.012, 0.2, None),
    (228.115, 1.8, (1.85478, 24.8)),  # 5
    (53.787, 3.19, None),
    (54.922, 9.82, (1.43387, 95.1)),
    (244.661, 12.9, None),
    (56.988, 6.15, (1.89286, 20.4)),
    (143.41, 0.3, None),  # 10
    (106.556, 1.5, (1.8042, 46.5)),
    (36.998, 11.01, (1.43875, 94.7)),
    (287.228, 2.0, None),
    (0.0, 1.89, None),  # 14: stop
    (2060.029, 1.2, (1.83481, 42.7)),  # 15
    (63.704, 31.52, None),
    (288.621, 3.43, (1.43875, 94.7)),
    (-91.977, 4.37, None),
    (151.454, 2.98, (2.00069, 25.5)),
    (-154.501, 1.3, (1.72916, 54.7)),  # 20
    (48.458, 3.45, None),
    (-92.062, 1.2, (1.72916, 54.7)),
    (97.879, 2.62, None),
    (74.517, 3.9, (1.71736, 29.5)),
    (-99.598, 0.45, None),  # 25
    (-80.109, 1.2, (1.92286, 20.9)),
    (-120.673, 15.0, None),
    (125.923, 6.79, (1.6134, 44.3)),
    (-32.48, 1.2, (1.59522, 67.7)),
    (49.025, 0.2, None),  # 30
    (43.296, 6.42, (1.66565, 35.6)),
    (-72.016, 1.2, (1.94595, 18)),
    (151.132, 2.0, None),
    (0.0, 2.0, (1.51633, 64.1)),
    (0.0, 27.4, None),  # 35
    (153.921, 1.4, (1.43875, 94.7)),
    (57.557, 5.17, (1.66565, 35.6)),
    (-437.624, 2.66, None),
    (-60.164, 1.6, (1.497, 81.6)),
    (-204.792, 55.69, None),  # 40
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -6.76072e-09, -8.09258e-14, 9.85458e-19, -1.39258e-22),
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
