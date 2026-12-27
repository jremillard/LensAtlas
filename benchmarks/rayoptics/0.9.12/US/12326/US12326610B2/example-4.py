"""US12326610B2/example-4: camera lens, 13 elements, 48.249 mm, f/1.86. RayOptics 0.9.12.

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
EPD = 48.249 / 1.86
HALF_FIELD = 24.1355

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.3907, 5.604, (1.89146, 25.9)),  # 1
    (61.193, 0.3, None),
    (48.4821, 1.2, (1.56786, 43.5)),
    (17.0494, 12.6099, None),
    (-24.3442, 1.2225, (1.66002, 29.8)),  # 5
    (24.602, 0.01, (1.56732, 42.8)),
    (24.602, 7.53, (1.63367, 61.2)),
    (-61.7999, 0.738, None),
    (0.0, 2.87, None),  # 9: stop
    (56.1321, 6.8402, (1.59282, 68.6)),  # 10
    (-56.4395, 0.3, None),
    (94.09, 6.0711, (1.5157, 55.8)),
    (-41.1566, 1.8, None),
    (-90.8229, 2.806, (1.5157, 55.8)),
    (-42.7675, 0.3, None),  # 15
    (223.6523, 2.545, (1.999, 18)),
    (-597.3776, 0.01, (1.56732, 42.8)),
    (-597.3776, 1.2, (1.64193, 48.1)),
    (26.6351, 11.2386, None),
    (395.2095, 6.5211, (1.5157, 55.8)),  # 20
    (-34.0953, 12.0712, None),
    (-23.1636, 1.2, (1.74373, 24.5)),
    (-52.8198, 12.9123, None),
    (0.0, 2.1, (1.5168, 64.2)),
    (0.0, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -3.39428e-06, -8.85129e-11, -2.5331e-11, 2.40292e-14),
    13: (0.0, 1.09393e-05, -1.3033e-08, 0.0, 0.0),
    15: (-1.42129, 1.18141e-05, -2.64056e-08, 3.18637e-11, 0.0),
    20: (0.0, 3.85717e-05, -4.0725e-08, 2.6022e-11, 0.0),
    21: (0.0, 1.85614e-05, -1.72363e-08, 4.11325e-12, -3.11109e-14),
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
