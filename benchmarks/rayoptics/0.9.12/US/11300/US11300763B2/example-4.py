"""US11300763B2/example-4: telephoto lens, 20 elements, 489.84 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18  # not given in the patent
EPD = 489.84 / 4.12
HALF_FIELD = 2.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (219.655, 10.73, (1.618, 63.4)),  # 1
    (-3012.869, 163.5, None),
    (59.914, 10.02, (1.43387, 95.1)),
    (4865.272, 0.2, None),
    (589.841, 1.8, (1.85478, 24.8)),  # 5
    (47.637, 0.2, None),
    (47.187, 8.26, (1.43387, 95.1)),
    (298.427, 21.03, None),
    (46.798, 5.01, (1.89286, 20.4)),
    (165.35, 0.3, None),  # 10
    (115.172, 1.5, (1.8042, 46.5)),
    (30.444, 6.97, (1.43875, 94.7)),
    (136.906, 2.0, None),
    (806.974, 1.2, (1.83481, 42.7)),
    (57.417, 15.24, None),  # 15
    (150.735, 3.0, (1.43875, 94.7)),
    (-116.306, 2.0, None),
    (0.0, 4.8, None),  # 18: stop
    (111.695, 3.63, (1.8, 29.8)),
    (-77.218, 1.3, (1.6968, 55.5)),  # 20
    (46.019, 2.84, None),
    (-83.07, 1.2, (1.72916, 54.7)),
    (124.163, 5.23, None),
    (36.314, 4.53, (1.54814, 45.8)),
    (604.977, 2.18, None),  # 25
    (0.0, 2.0, (1.51633, 64.1)),
    (0.0, 16.44, None),
    (132.934, 4.41, (1.6134, 44.3)),
    (-64.251, 1.2, (1.59522, 67.7)),
    (28.401, 0.2, None),  # 30
    (28.442, 12.13, (1.66565, 35.6)),
    (-31.162, 1.2, (1.94595, 18)),
    (-156.312, 2.51, None),
    (-45.608, 1.4, (1.43875, 94.7)),
    (98.837, 4.97, (1.66565, 35.6)),  # 35
    (-71.558, 2.68, None),
    (-32.0, 1.6, (1.497, 81.6)),
    (-61.495, 55.61, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -8.027e-09, -1.86355e-13, 2.89947e-18, -7.42167e-22),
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
