"""US9110231B2/embodiment-5: camera lens, 12 elements, 1 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1 / 1.25
HALF_FIELD = 43.6641

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.4734, 0.0859, (1.62041, 60.3)),  # 1
    (0.9395, 1.0475, None),
    (-1.238, 0.0687, (1.84666, 23.8)),
    (9.6955, 0.3983, (1.95375, 32.3)),
    (-1.585, 0.0043, None),  # 5
    (1.3418, 0.556, (1.816, 46.7)),
    (-1.9723, 0.0515, (1.72825, 28.3)),
    (47.1433, 0.0703, None),
    (0.0, 0.1718, None),  # 9: stop
    (-2.6529, 0.0515, (1.64769, 33.8)),  # 10
    (1.3961, 0.1652, (2.001, 29.1)),
    (9.8345, 0.0749, None),
    (2.0988, 0.0881, (1.8042, 46.5)),
    (6.106, 0.2704, None),
    (-2.9141, 0.0387, (1.82115, 24.1)),  # 15
    (4.8875, 0.0974, None),
    (4.7545, 0.339, (1.7433, 49.2)),
    (-0.8785, 0.0429, None),
    (-1.3546, 0.2562, (1.48749, 70.4)),
    (-0.7409, 0.0515, (1.82115, 24.1)),  # 20
    (-3.0461, 0.451486, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, -6.39656e-01, 7.24302e-01, -1.17882e+01, 5.08219e+01, -9.65294e+01),
    21: (0.0, -9.70337e-03, -3.89218e-01, 1.16112e+00, -1.65673e+00, 1.04114e+00),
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
