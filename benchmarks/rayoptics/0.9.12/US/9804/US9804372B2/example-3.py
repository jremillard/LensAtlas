"""US9804372B2/example-3: camera lens, 10 elements, 30 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 30 / 3.6
HALF_FIELD = 24.48

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (30.812, 0.7, (1.58313, 59.4)),  # 1
    (7.969, 3.68, None),
    (-190.474, 1.27, (1.85478, 24.8)),
    (-28.319, 3.09, None),
    (-21.18, 0.6, (1.6968, 55.5)),  # 5
    (-36.459, 5.65, None),
    (0.0, 3.35, None),  # 7: stop
    (22.38, 3.84, (1.497, 81.5)),
    (-22.323, 1.45, None),
    (-71.851, 0.6, (1.85478, 24.8)),  # 10
    (34.467, 1.94, (1.497, 81.5)),
    (-438.352, 0.15, None),
    (33.224, 3.33, (1.58313, 59.4)),
    (-17.325, 0.5, None),
    (77.106, 1.51, (1.80809, 22.8)),  # 15
    (-82.773, 1.0, (1.7725, 49.6)),
    (16.455, 26.35, None),
    (-31.477, 2.0, (1.48749, 70.2)),
    (-30.109, 13.99, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.375093, -3.42161e-06, 7.08749e-07, -4.04432e-08, 5.14453e-10),
    13: (5.60586, -5.62247e-05, -1.37042e-07, 8.66582e-09, -7.10069e-11),
    14: (0.133673, 6.81269e-05, -2.54151e-08, 9.16855e-09, -6.75387e-11),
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
