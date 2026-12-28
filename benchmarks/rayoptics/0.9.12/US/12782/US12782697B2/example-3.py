"""US12782697B2/example-3: camera lens, 29 elements, 7.59 mm, f/1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 31
EPD = 7.59 / 1.76
HALF_FIELD = 35.92

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2051.267, 6.0, (1.83481, 42.7)),  # 1
    (340.724, 1.5, None),
    (339.336, 24.67, (1.43387, 95.1)),
    (-827.182, 0.2, None),
    (591.122, 13.61, (1.43387, 95.1)),  # 5
    (-1775.457, 24.17, None),
    (367.772, 18.15, (1.43387, 95.1)),
    (-2793.41, 0.25, None),
    (279.644, 18.36, (1.43387, 95.1)),
    (2958.242, 1.6, None),  # 10
    (191.033, 14.87, (1.43387, 95.1)),
    (405.065, 3.71, None),
    (-298.512, 2.2, (2.00331, 28.3)),
    (33.141, 11.65, None),
    (-44.679, 1.45, (1.79952, 42.2)),  # 15
    (47.964, 11.72, (1.89285, 20.4)),
    (-47.644, 3.42, None),
    (-36.893, 2.0, (1.83481, 42.7)),
    (-88.249, 292.07, None),
    (110.037, 10.87, (1.788, 47.4)),  # 20
    (6443.817, 5.64, None),
    (140.857, 15.39, (1.43875, 94.7)),
    (-147.451, 0.5, None),
    (151.512, 2.5, (1.85478, 24.8)),
    (72.501, 7.77, None),  # 25
    (81.681, 15.05, (1.497, 81.5)),
    (-251.082, 2.6, (1.84666, 23.8)),
    (3254.834, 0.2, None),
    (274.172, 7.34, (1.59522, 67.7)),
    (-200.791, 2.96, None),  # 30
    (0.0, 3.36, None),  # 31: stop
    (-404.772, 1.4, (1.8919, 37.1)),
    (38.439, 0.96, None),
    (33.482, 3.84, (1.92286, 18.9)),
    (69.018, 5.81, None),  # 35
    (-45.006, 1.5, (1.883, 40.8)),
    (-62.275, 6.73, None),
    (-121.433, 1.5, (1.8919, 37.1)),
    (50.539, 4.63, (1.84666, 23.8)),
    (-288.548, 3.18, None),  # 40
    (-53.549, 1.5, (1.883, 40.8)),
    (117.689, 8.27, (1.51742, 52.4)),
    (-29.559, 11.89, None),
    (65.597, 5.31, (1.53172, 48.8)),
    (-89.878, 1.4, None),  # 45
    (-71.807, 1.5, (1.8919, 37.1)),
    (36.179, 7.38, (1.48749, 70.2)),
    (-87.097, 0.2, None),
    (121.849, 7.28, (1.51633, 64.1)),
    (-34.627, 1.5, (1.883, 40.8)),  # 50
    (-84.471, 0.2, None),
    (78.343, 6.31, (1.54814, 45.8)),
    (-52.748, 10.0, None),
    (0.0, 33.0, (1.60859, 46.4)),
    (0.0, 13.2, (1.51633, 64.2)),  # 55
    (0.0, 13.29, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    13: (-2.0, -2.73241e-08, 2.7631e-06, -3.97657e-08, 2.17763e-08, -5.5716e-09, 7.31716e-10, -5.48993e-11, 2.12621e-12, -7.24465e-15, -3.51253e-15, 1.87154e-16, -4.90923e-18, 6.80212e-20, -3.8154e-22),
    21: (-2.0, -2.98974e-07, 3.81456e-07, -3.71294e-09, 1.68328e-10, -9.50631e-13, -3.88813e-13, 2.56457e-14, -8.70461e-16, 2.02234e-17, -3.54086e-19, 4.69131e-21, -6.39506e-23, 1.06042e-24, -9.07629e-27),
    29: (-0.265794, -9.04623e-07, 6.42526e-08, -8.71268e-08, 1.27033e-08, -1.10114e-09, 5.47492e-11, -1.30327e-12, -3.08385e-15, 7.46774e-16, 4.94591e-18, -1.1374e-18, 3.18895e-20, -3.85637e-22, 1.78549e-24),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
