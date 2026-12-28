"""US8605195B2/example-5: miniature camera lens, 4 elements, 3.294 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.294 / 2.8
HALF_FIELD = 34.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.378, 0.571, (1.5447, 56.2)),  # 1
    (-6.37, 0.0, None),
    (0.0, 0.05, None),  # 3: stop
    (-50.422, 0.33, (1.632, 23.4)),
    (2.523, 0.445, None),  # 5
    (-2.536, 0.893, (1.5447, 56.2)),
    (-0.704, 0.126, None),
    (-2.649, 0.45, (1.5447, 56.2)),
    (1.161, 0.49, None),
    (0.0, 0.145, (1.5163, 64.1)),  # 10
    (0.0, 0.506504, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.56202, -5.2445e-03, -7.0419e-02, 1.0623e-01, -2.9497e-01, 0.0, 0.0),
    2: (7.5595, 2.774e-02, -3.5539e-02, -7.4147e-01, 9.5343e-01, 0.0, 0.0),
    4: (50.0, 1.712e-01, -6.5756e-02, -5.446e-01, 1.0906e+00, -6.3113e-01, 0.0),
    5: (4.0363, 1.6733e-01, 1.2182e-01, -4.887e-01, 1.5244e+00, -1.5559e+00, 0.0),
    6: (-0.20214, -9.533e-02, -1.332e-01, 4.4773e-01, -6.5022e-01, 5.5041e-01, 0.0),
    7: (-3.7041, -3.6731e-01, 4.2581e-01, -4.961e-01, 3.715e-01, -1.1363e-01, 0.0),
    8: (-38.577, -2.3817e-01, 1.4388e-01, -1.8988e-02, -1.8428e-02, 8.3604e-03, -1.1331e-03),
    9: (-11.076, -1.3205e-01, 7.3334e-02, -3.2747e-02, 8.7685e-03, -1.3833e-03, 9.9176e-05),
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
