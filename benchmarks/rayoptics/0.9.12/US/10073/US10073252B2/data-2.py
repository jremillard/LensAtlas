"""US10073252B2/data-2: wide-angle lens, 6 elements, 2.38 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 2.38 / 2.88
HALF_FIELD = 74.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.671, 0.6, (1.79136, 47)),  # 1
    (3.509, 1.35, None),
    (7.325, 0.5, (1.72422, 54.4)),
    (2.16, 1.88, None),
    (9.072, 1.13, (1.84712, 23.8)),  # 5
    (-41.834, 0.12, None),
    (0.0, 2.2, None),  # 7: stop
    (7.626, 2.05, (1.61881, 63.9)),
    (-4.32, 0.1, None),
    (8.497, 0.45, (1.95906, 17.5)),  # 10
    (3.894, 2.23, (1.48749, 70.2)),
    (-20.651, 4.31, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -4.28468e-03, 3.475e-04, -4.70858e-04),
    8: (0.0, -1.56532e-03, 3.10629e-04, 0.0),
    9: (0.0, 3.33603e-03, 9.66173e-05, 2.93916e-05),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
