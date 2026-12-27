"""US8400719B2/example-6: camera lens, 7 elements, 21 mm, f/1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 21 / 1.76
HALF_FIELD = 27.6727

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.9437, 2.3791, (1.95, 45)),  # 1
    (47.7283, 0.2, None),
    (15.4191, 2.2492, (1.68893, 31.1)),
    (11.3321, 4.7357, None),
    (0.0, 3.9088, None),  # 5: stop
    (-9.2215, 0.7, (1.6, 30)),
    (20.3804, 0.01, (1.56732, 42.8)),
    (20.3804, 4.4405, (1.85808, 47.3)),
    (-10.0129, 0.2, None),
    (-9.3405, 0.7, (1.62004, 36.3)),  # 10
    (-1662.6866, 0.4603, None),
    (63.7538, 3.5174, (1.95, 45)),
    (-17.4577, 16.502093, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 7.83179e-07, -4.3896e-07, 0.0),
    11: (0.0, 1.07095e-04, -6.69901e-08, -2.26973e-09),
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
