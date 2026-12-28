"""US8854747B2/example-3: camera lens, 7 elements, 20 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 20 / 2.3
HALF_FIELD = 34.33

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-33.227, 0.7, (1.51742, 52.4)),  # 1
    (12.076, 1.46, None),
    (14.691, 3.95, (1.83481, 42.7)),
    (-62.386, 2.95, None),
    (0.0, 1.79, None),  # 5: stop
    (20.852, 4.88, (1.883, 40.8)),
    (-8.162, 0.8, (1.7847, 26.3)),
    (21.452, 3.02, None),
    (-7.6, 0.8, (1.60342, 38)),
    (-129.698, 0.25, None),  # 10
    (54.254, 5.34, (1.883, 40.8)),
    (-16.889, 0.57, None),
    (-125.979, 2.46, (1.58313, 59.4)),
    (-22.664, 12.49, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -8.95334e-05, -3.30014e-07, -6.38181e-09, -7.20222e-14, -1.49295e-13),
    14: (0.0, 4.67959e-05, -3.01129e-07, -1.33569e-09, -9.23216e-12, 3.68884e-14),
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
