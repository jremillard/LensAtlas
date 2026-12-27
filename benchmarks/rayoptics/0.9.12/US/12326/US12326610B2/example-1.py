"""US12326610B2/example-1: camera lens, 10 elements, 48.254 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 48.254 / 1.86
HALF_FIELD = 24.1432

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (38.4274, 5.523, (1.85996, 30.5)),  # 1
    (94.1939, 0.3, None),
    (43.2106, 1.2, (1.497, 81.6)),
    (18.2117, 15.5101, None),
    (-25.8213, 1.2, (1.65794, 31.1)),  # 5
    (27.1566, 0.01, (1.56732, 42.8)),
    (27.1566, 7.53, (1.59269, 65.3)),
    (-56.6176, 0.738, None),
    (0.0, 2.87, None),  # 9: stop
    (48.0849, 8.0445, (1.59282, 68.6)),  # 10
    (-47.1784, 0.3, None),
    (72.8346, 5.1115, (1.5157, 55.8)),
    (-66.2629, 1.8, None),
    (33.7007, 2.0, (1.51607, 56.3)),
    (16.818, 12.8959, None),  # 15
    (286.1473, 6.2658, (1.5157, 55.8)),
    (-34.8352, 12.5012, None),
    (-20.1245, 1.2, (1.54157, 51.7)),
    (-54.8364, 12.9, None),
    (0.0, 2.1, (1.5168, 64.2)),  # 20
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -4.36516e-06, 4.2794e-09, -1.3168e-11, -1.14476e-15),
    13: (0.0, 8.55335e-06, -3.38027e-09, 0.0, 0.0),
    14: (0.0, -3.20814e-05, 3.0404e-08, -9.83934e-12, 0.0),
    15: (-1.42129, -2.12498e-08, 8.60734e-09, 2.95476e-11, 0.0),
    16: (0.0, 3.3529e-05, -1.49631e-08, -2.39445e-12, 0.0),
    17: (0.0, 1.74131e-05, -1.58208e-08, 3.47625e-11, -1.23868e-13),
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
