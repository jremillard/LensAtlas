"""US11300763B2/example-3: telephoto lens, 17 elements, 390.15 mm, f/2.91. RayOptics 0.9.12.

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
EPD = 390.15 / 2.91
HALF_FIELD = 3.17

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (204.916, 17.53, (1.497, 81.5)),  # 1
    (-560.323, 155.11, None),
    (55.653, 11.71, (1.43387, 95.1)),
    (-906.488, 0.3, None),
    (603.672, 1.8, (1.85478, 24.8)),  # 5
    (39.895, 0.61, None),
    (40.089, 10.35, (1.43387, 95.1)),
    (274.117, 7.48, None),
    (46.77, 7.05, (1.89286, 20.4)),
    (305.115, 0.2, None),  # 10
    (171.992, 1.5, (1.804, 46.5)),
    (30.98, 8.16, (1.43875, 94.7)),
    (225.443, 1.74, None),
    (0.0, 1.0, None),  # 14: stop
    (966.501, 1.3, (1.7432, 49.3)),  # 15
    (45.459, 20.37, None),
    (328.466, 2.73, (1.51742, 52.4)),
    (-94.698, 2.0, None),
    (129.182, 4.24, (1.8061, 33.3)),
    (-54.881, 1.4, (1.53775, 74.7)),  # 20
    (42.446, 4.86, None),
    (-58.304, 1.4, (1.76385, 48.5)),
    (59.365, 2.69, None),
    (61.179, 7.92, (1.66565, 35.6)),
    (-39.245, 1.7, (1.43875, 94.7)),  # 25
    (83.633, 3.65, None),
    (72.159, 8.81, (1.66565, 35.6)),
    (-40.604, 1.8, (1.94595, 18)),
    (-506.009, 15.98, None),
    (83.596, 3.31, (1.85478, 24.8)),  # 30
    (263.097, 38.43, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.26814e-08, -5.40105e-13, 3.39277e-18, -9.9534e-22),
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
