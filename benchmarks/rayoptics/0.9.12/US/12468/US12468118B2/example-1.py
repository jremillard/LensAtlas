"""US12468118B2/example-1: wide-angle lens, 15 elements, 9.347 mm, f/1.77. RayOptics 0.9.12.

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
EPD = 9.347 / 1.77
HALF_FIELD = 49.8179

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.5241, 1.3, (1.8042, 46.5)),  # 1
    (11.4951, 2.8898, None),
    (10.1831, 2.5, (1.5338, 55.6)),
    (6.6667, 4.6172, None),
    (20.3566, 0.8, (1.497, 81.6)),  # 5
    (9.3296, 3.3755, None),
    (0.0, 0.7, (1.59349, 67)),
    (8.6196, 0.01, (1.56732, 42.8)),
    (8.6196, 6.0, (1.5927, 35.4)),
    (-96.2175, 1.3482, None),  # 10
    (52.5474, 2.6593, (1.75211, 25)),
    (-144.266, 2.8, None),
    (0.0, 1.9743, None),  # 13: stop
    (27.9431, 1.0, (2.001, 29.1)),
    (10.5308, 0.01, (1.56732, 42.8)),  # 15
    (10.5308, 6.1121, (1.497, 81.6)),
    (-20.1096, 0.2, None),
    (26.3044, 5.2209, (1.58575, 59.5)),
    (-15.6869, 1.201, None),
    (41.5013, 2.2119, (1.94595, 18)),  # 20
    (-187.3904, 0.01, (1.56732, 42.8)),
    (-187.3904, 0.6, (1.84666, 23.8)),
    (12.6474, 5.1035, None),
    (157.2184, 2.7252, (1.62299, 58.1)),
    (-29.5709, 10.43, None),  # 25
    (0.0, 4.2, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.413601, -4.83155e-05, 9.17529e-08, -1.33747e-08, 1.42533e-10, -5.26229e-13),
    4: (-0.748255, -2.83442e-05, 9.67121e-07, -8.90069e-08, 1.25287e-09, -6.87122e-12),
    18: (0.0, -4.21347e-05, 1.05188e-08, -1.99866e-09, -8.71399e-12, 9.90029e-14),
    19: (0.0, 2.64024e-05, -4.74134e-07, -1.82935e-10, -5.27974e-12, -8.61303e-14),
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
