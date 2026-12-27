"""US12326546B2/example-3: wide-angle lens, 15 elements, 19.175 mm, f/1.88. RayOptics 0.9.12.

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
EPD = 19.175 / 1.88
HALF_FIELD = 48.445

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (42.5762, 5.5887, (1.58144, 40.9)),  # 1
    (91.8932, 2.4026, None),
    (46.1343, 1.0, (1.90366, 31.3)),
    (14.1042, 6.1725, None),
    (31.8966, 1.0, (1.59282, 68.6)),  # 5
    (17.2625, 4.2981, None),
    (101.3949, 1.0, (1.437, 95.1)),
    (31.1098, 3.3094, None),
    (527.3998, 7.0133, (2.001, 29.1)),
    (-34.5941, 2.8105, None),  # 10
    (-11.2032, 2.2154, (1.58699, 59.5)),
    (-16.0138, 4.5811, None),
    (0.0, 2.6, None),  # 13: stop
    (50.3914, 6.1981, (1.59282, 68.6)),
    (-34.7047, 0.5, None),  # 15
    (137.4474, 2.07, (1.64769, 33.8)),
    (6883.03, 0.5, None),
    (69.5589, 1.0, (1.91082, 35.2)),
    (15.1655, 0.01, (1.56732, 42.8)),
    (15.1655, 7.776, (1.55032, 75.5)),  # 20
    (-89.3985, 2.1371, None),
    (236.8208, 5.2027, (1.58699, 59.5)),
    (-32.7172, 1.8736, None),
    (-37.5456, 3.0399, (1.58699, 59.5)),
    (461.5252, 7.0167, None),  # 25
    (68.7517, 8.1187, (1.59349, 67)),
    (-28.8313, 0.3711, None),
    (-56.1936, 1.3944, (1.84666, 23.8)),
    (120.6854, 18.786627, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.879475, 2.49983e-04, -9.14352e-07, 2.48418e-09, 0.0),
    12: (0.11016, 2.4166e-04, -5.00473e-07, 7.68041e-10, 4.63103e-12),
    22: (0.0, 1.93299e-05, -1.37964e-07, 4.59455e-10, 3.25229e-13),
    23: (0.0, 2.70521e-05, -2.54348e-07, 1.17625e-09, -2.40687e-12),
    24: (0.267092, 1.51171e-04, -6.95355e-07, 2.31329e-09, -4.60797e-12),
    25: (1.0, 1.52464e-04, -3.66743e-07, 3.63255e-10, -6.45997e-13),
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
