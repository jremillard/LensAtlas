"""US9958656B2/example-13: wide-angle lens, 14 elements, 6.95 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 6.95 / 2.88
HALF_FIELD = 58.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.0, 2.5, (1.883, 40.8)),  # 1
    (22.53, 4.89, None),
    (27.243, 2.5, (1.883, 40.8)),
    (18.157, 2.79, None),
    (20.564, 2.5, (1.8061, 40.88)),  # 5
    (11.636, 11.44, None),
    (-73.513, 1.75, (1.497, 81.54)),
    (24.987, 4.2, (1.90366, 31.32)),
    (98.362, 29.0, None),
    (16.348, 3.72, (1.8061, 40.88)),  # 10
    (21.877, 6.8, None),
    (0.0, 1.25, None),  # 12: stop
    (37.981, 0.95, (1.72, 46.02)),
    (26.359, 3.22, (1.497, 81.54)),
    (-15.49, 1.44, None),  # 15
    (-10.95, 0.8, (1.51633, 64.14)),
    (12.238, 2.98, (1.497, 81.54)),
    (170.879, 0.15, None),
    (20.681, 4.25, (1.437, 95.1)),
    (-17.74, 0.15, None),  # 20
    (112.166, 2.85, (1.497, 81.61)),
    (-18.752, 1.0, None),
    (-137.026, 0.8, (1.90366, 31.32)),
    (19.525, 1.64, None),
    (39.261, 4.13, (1.51633, 64.06)),  # 25
    (-34.524, 15.52, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 6.57195e-05, -5.09445e-07, 1.47888e-09, -1.69855e-12, 0.0),
    6: (-0.5, 7.32025e-05, -7.37876e-07, -3.81674e-10, 1.47076e-11, -4.50516e-14),
    10: (0.0, 4.79125e-05, 4.73335e-08, 7.67036e-09, -5.60898e-11, 0.0),
    11: (5.585, 2.36048e-05, -3.8429e-07, 1.77462e-08, -3.54139e-10, 0.0),
    21: (0.0, -8.24382e-05, -6.06057e-07, 4.46043e-09, 3.33433e-11, 0.0),
    22: (0.0, 1.56244e-05, -5.11423e-07, 7.02354e-09, 2.24911e-11, 0.0),
    25: (0.0, 4.75833e-06, -2.33909e-07, 8.62893e-10, 0.0, 0.0),
    26: (0.0, 2.88478e-05, -2.44406e-07, 7.6429e-10, -5.65104e-12, 3.44034e-14),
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
