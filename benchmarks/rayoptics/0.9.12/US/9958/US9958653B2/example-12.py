"""US9958653B2/example-12: wide-angle lens, 14 elements, 12.22 mm, f/1.28. RayOptics 0.9.12.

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
EPD = 12.22 / 1.28
HALF_FIELD = 46.215

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.722, 1.5, (1.48749, 70.23)),  # 1
    (17.855, 7.13, None),
    (36.016, 1.5, (1.497, 81.61)),
    (15.632, 4.52, None),
    (18.581, 1.5, (1.8061, 40.92)),  # 5
    (11.935, 1.94, None),
    (24.6, 7.59, (2.001, 29.13)),
    (-31.878, 2.38, (1.54814, 45.79)),
    (16.765, 8.06, None),
    (-26.687, 1.2, (1.85478, 24.8)),  # 10
    (23.196, 5.57, (1.72, 43.69)),
    (-32.692, 0.8, None),
    (0.0, 0.4, None),  # 13: stop
    (53.958, 5.01, (1.91082, 35.25)),
    (-30.706, 0.55, None),  # 15
    (60.71, 5.8, (1.497, 81.61)),
    (-19.901, 1.2, (2.001, 29.13)),
    (-41.858, 2.42, None),
    (-234.486, 3.86, (1.84666, 23.78)),
    (-18.422, 1.01, (1.76182, 26.52)),  # 20
    (29.085, 6.88, None),
    (36.524, 6.22, (1.6935, 53.21)),
    (-19.09, 0.41, None),
    (-51.703, 2.0, (1.84666, 23.78)),
    (-133.252, 11.37, None),  # 25
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -8.59295e-05, -1.94871e-08, -6.46329e-11),
    6: (-0.634, -8.64751e-05, -1.30688e-07, 3.4252e-10),
    21: (0.0, 1.79113e-05, 3.98127e-08, -9.48115e-11),
    22: (0.0, -3.31913e-06, 3.95668e-08, -5.21567e-11),
    23: (0.0, 4.54848e-05, -2.78523e-08, 1.95054e-10),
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
