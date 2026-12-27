"""US12392998B2/example-3: wide-angle lens, 4 elements, 0.584 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.584 / 2.88
HALF_FIELD = 58.99

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.24, (1.5168, 64.2)),  # 1
    (0.0, 0.2, (1.5229, 50.3)),
    (0.2609, 0.35, None),
    (0.3186, 0.363, (1.5229, 50.3)),
    (0.0, 0.3, (1.5168, 64.2)),  # 5
    (0.0, 0.147, None),  # 6: stop
    (0.5939, 0.05, (1.63, 24)),
    (0.3208, 0.424, (1.5229, 50.3)),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.3, (1.5168, 64.2)),  # 10
    (0.0, 0.02, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.73945, 2.55076e+00, -1.55852e+01, 5.63286e+01, -2.01179e+02, 4.31905e+02, -3.57624e+02),
    4: (-3.1935, 8.26777e+00, -8.19479e+01, 7.54371e+02, -5.09583e+03, 1.78101e+04, -2.44071e+04),
    7: (-23.1968, 6.57776e+00, -9.94286e+01, 7.52174e+02, -2.79487e+03, 4.3691e+03, -1.41223e+03),
    8: (-1.07182, 7.01018e+00, -1.29129e+02, 7.83284e+02, -2.07389e+03, 1.99522e+03, 5.96501e+01),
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
