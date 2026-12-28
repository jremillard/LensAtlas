"""US9417436B2/example-3: camera lens, 14 elements, 35.22 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 35.22 / 1.45
HALF_FIELD = 31.56

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (58.151, 3.67, (1.58313, 59.4)),  # 1
    (26.609, 11.23, None),
    (0.0, 1.93, (1.48749, 70.2)),
    (47.766, 4.41, None),
    (426.728, 3.71, (1.91082, 35.3)),  # 5
    (-139.476, 5.84, None),
    (-39.277, 1.84, (1.59551, 39.2)),
    (305.406, 2.09, None),
    (84.082, 7.09, (1.883, 40.8)),
    (-80.281, 0.2, None),  # 10
    (620.405, 7.2, (1.497, 81.5)),
    (-40.008, 1.2, (1.7552, 27.5)),
    (-66.912, 7.63, None),
    (44.776, 5.91, (1.91082, 35.3)),
    (-1578.636, 0.97, None),  # 15
    (183.879, 5.12, (1.497, 81.5)),
    (-53.836, 1.56, (1.65412, 39.7)),
    (29.931, 5.99, None),
    (0.0, 6.96, None),  # 19: stop
    (-22.265, 1.86, (1.7552, 27.5)),  # 20
    (-2294.463, 3.56, (1.59522, 67.7)),
    (-63.002, 0.23, None),
    (89.422, 7.14, (1.59522, 67.7)),
    (-34.732, 0.3, None),
    (-141.12, 4.33, (1.854, 40.4)),  # 25
    (-44.005, 39.019573, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -6.70614e-07, -3.58847e-09, 6.59574e-12, -1.46451e-14, 8.71825e-18),
    25: (0.0, -6.60341e-06, -7.419e-10, -4.55318e-12, 2.18534e-15, -1.01563e-18),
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
