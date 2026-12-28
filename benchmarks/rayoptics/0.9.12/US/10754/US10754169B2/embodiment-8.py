"""US10754169B2/embodiment-8: camera lens, 15 elements, 82.88 mm, f/1.45. RayOptics 0.9.12.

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
EPD = 82.88 / 1.45
HALF_FIELD = 14.63

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (91.265, 7.42, (1.5927, 35.3)),  # 1
    (653.117, 0.15, None),
    (51.322, 6.97, (1.72916, 54.7)),
    (110.069, 3.93, None),
    (145.278, 1.8, (1.65412, 39.7)),  # 5
    (35.535, 5.09, None),
    (78.889, 7.48, (1.59522, 67.7)),
    (-122.377, 1.2, (1.65412, 39.7)),
    (163.38, 18.44, None),
    (133.86, 1.2, (1.69895, 30.1)),  # 10
    (29.462, 8.54, (1.8515, 40.8)),
    (376.721, 2.49, None),
    (0.0, 1.5, None),  # 13: stop
    (242.353, 1.0, (1.72825, 28.5)),
    (36.565, 6.41, None),  # 15
    (-57.835, 1.0, (1.59551, 39.2)),
    (42.485, 5.49, (1.92286, 20.9)),
    (-947.299, 2.0, None),
    (64.985, 7.9, (1.804, 46.6)),
    (-45.493, 1.2, (1.85478, 24.8)),  # 20
    (133.263, 1.73, None),
    (440.703, 6.19, (1.91082, 35.3)),
    (-42.161, 1.4, (1.5927, 35.3)),
    (39.851, 7.24, (1.8322, 40.1)),
    (-350.28, -0.05, None),  # 25
    (0.0, 38.18, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    25: (171.721, 3.2727e-06, -2.07042e-10, 4.15642e-12, -3.82721e-15),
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
