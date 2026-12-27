"""US12468118B2/example-4: wide-angle lens, 12 elements, 9.315 mm, f/1.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 9.315 / 1.77
HALF_FIELD = 49.938

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.1623, 1.5, (1.87071, 40.7)),  # 1
    (10.688, 2.8392, None),
    (21.7452, 2.3, (1.51602, 56.5)),
    (11.3452, 5.5288, None),
    (146.907, 1.0, (1.497, 81.6)),  # 5
    (12.0468, 0.01, (1.56732, 42.8)),
    (12.0468, 4.0, (1.84666, 23.8)),
    (14.3627, 6.8102, None),
    (39.1825, 2.6924, (1.90366, 31.3)),
    (-39.1825, 4.8668, None),  # 10
    (0.0, 1.7, None),  # 11: stop
    (33.3168, 0.8, (2.001, 29.1)),
    (10.6436, 0.01, (1.56732, 42.8)),
    (10.6436, 4.4355, (1.55032, 75.5)),
    (-37.8343, 2.5703, None),  # 15
    (21.1788, 4.3302, (1.61881, 63.9)),
    (-18.5674, 1.2015, None),
    (34.0623, 0.8, (1.91082, 35.2)),
    (12.8571, 5.1519, None),
    (168.509, 2.4531, (1.59283, 68.6)),  # 20
    (-28.2574, 10.8, None),
    (0.0, 4.2, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 3.3448e-04, -2.40675e-06, 1.77608e-08, -7.00153e-11, 0.0, 0.0),
    4: (0.0, 3.78767e-04, -3.23045e-06, 2.23521e-08, -3.15635e-10, 0.0, 0.0),
    16: (0.0, -3.85694e-05, 3.29081e-07, -8.57234e-09, 5.88995e-11, 1.09634e-13, 1.8939e-21),
    17: (0.0, 3.48156e-05, -9.85426e-08, -5.80609e-09, 3.59244e-11, 2.12753e-13, -1.80773e-21),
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
