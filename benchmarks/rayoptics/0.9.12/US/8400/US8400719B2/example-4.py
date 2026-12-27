"""US8400719B2/example-4: camera lens, 9 elements, 19.999 mm, f/1.76. RayOptics 0.9.12.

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
EPD = 19.999 / 1.76
HALF_FIELD = 28.8697

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.9051, 3.0221, (1.89635, 34.1)),  # 1
    (-67.5303, 0.6223, None),
    (-31.7505, 1.0, (1.57678, 41.1)),
    (28.626, 3.0945, None),
    (0.0, 3.6491, None),  # 5: stop
    (-8.3175, 0.7, (1.75447, 26.7)),
    (17.5463, 0.01, (1.56732, 42.8)),
    (17.5463, 2.4762, (1.883, 40.8)),
    (-28.6211, 0.2, None),
    (20.6426, 3.7947, (1.883, 40.8)),  # 10
    (-16.5953, 0.01, (1.56732, 42.8)),
    (-16.5953, 0.7, (1.62169, 35.3)),
    (16.6287, 0.9646, None),
    (21.4792, 2.999, (1.883, 40.8)),
    (-36.4117, 16.76415, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -8.40576e-05, -1.19409e-06, 0.0),
    14: (0.0, 5.76001e-06, 2.37507e-07, 3.2813e-09),
    15: (-1.0, 1.10937e-04, 3.0943e-07, 6.968e-09),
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
