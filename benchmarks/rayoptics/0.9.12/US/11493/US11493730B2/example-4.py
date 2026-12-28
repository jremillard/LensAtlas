"""US11493730B2/example-4: camera lens, 15 elements, 24 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 24 / 1.8
HALF_FIELD = 42.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (42.958, 1.5, (1.883, 40.8)),  # 1
    (22.723, 5.76, None),
    (52.959, 1.5, (1.497, 81.5)),
    (19.543, 14.68, None),
    (48.716, 4.57, (2.0033, 28.3)),  # 5
    (-69.781, 0.1, None),
    (-146.982, 1.5, (1.58913, 61.1)),
    (46.911, 7.11, None),
    (-29.095, 1.5, (1.7552, 27.5)),
    (32.057, 6.86, (1.883, 40.8)),  # 10
    (-29.489, 0.57, None),
    (58.814, 1.5, (1.834, 37.2)),
    (18.364, 5.5, (1.51633, 64.1)),
    (-450.458, 0.5, None),
    (0.0, 9.72, None),  # 15: stop
    (33.339, 1.8, (1.755, 52.3)),
    (54.878, 0.1, None),
    (29.277, 7.18, (1.497, 81.5)),
    (-241.601, 0.5, None),
    (67.831, 1.5, (1.90525, 35)),  # 20
    (21.669, 4.99, None),
    (34.537, 6.51, (1.8, 29.8)),
    (-40.87, 0.15, None),
    (-77.991, 1.5, (1.8081, 22.8)),
    (52.95, 0.42, None),  # 25
    (64.506, 2.14, (1.43875, 94.7)),
    (299.876, 3.79, None),
    (-69.528, 1.5, (1.854, 40.4)),
    (-231.103, 15.06, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 6.49747e-06, 1.22446e-08, 6.29862e-11),
    28: (0.0, -2.21865e-05, -3.07822e-08, -1.01299e-11),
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
