"""US12386161B2/example-3: camera lens, 15 elements, 99 mm, f/1.44. RayOptics 0.9.12.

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
EPD = 99 / 1.44
HALF_FIELD = 12.33

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (86.709, 7.2, (1.618, 63.4)),  # 1
    (369.488, 0.2, None),
    (69.023, 7.29, (1.497, 81.5)),
    (197.73, 0.2, None),
    (61.193, 14.21, (1.497, 81.5)),  # 5
    (-127.175, 2.0, (1.8707, 40.7)),
    (93.34, 0.21, None),
    (95.976, 5.85, (1.497, 81.5)),
    (178.462, 3.01, None),
    (392.711, 3.45, (1.94594, 18)),  # 10
    (-223.486, 0.2, None),
    (247.577, 1.85, (1.83481, 42.7)),
    (40.471, 15.82, None),
    (0.0, 4.82, None),  # 14: stop
    (-63.837, 1.4, (1.72825, 28.5)),  # 15
    (44.3, 9.51, (1.8707, 40.7)),
    (-74.293, 6.91, None),
    (43.005, 4.33, (1.72916, 54.7)),
    (141.112, 1.4, (1.69895, 30.1)),
    (66.919, 2.02, None),  # 20
    (114.498, 8.3, (1.7645, 49.1)),
    (-112.43, 1.0, None),
    (89.498, 2.96, (1.92286, 20.9)),
    (1396.785, 1.2, (1.673, 38.3)),
    (29.039, 8.92, None),  # 25
    (-57.271, 2.0, (1.58313, 59.4)),
    (-140.719, 17.24, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    21: (0.0, -6.61737e-06, -5.27557e-09, -7.47702e-12),
    22: (0.0, -4.30497e-06, -4.81815e-09, -3.46829e-12),
    26: (0.0, -1.91464e-05, 2.29584e-08, -2.64435e-11),
    27: (0.0, -1.95897e-05, 2.30203e-08, -1.63145e-11),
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
