"""US7649699B2/embodiment-5: wide-angle lens, 18 elements, 14.35 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 14.35 / 2.89
HALF_FIELD = 56.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.598, 3.0, (1.78, 50)),  # 1
    (31.238, 12.29, None),
    (63.674, 7.47, (1.6406, 58.4)),
    (68.032, 0.8, (1.7127, 13.8)),
    (79.476, 0.05, (1.6959, 17.7)),  # 5
    (68.33, 0.15, None),
    (39.761, 1.8, (1.78, 50)),
    (16.943, 7.75, None),
    (70.105, 1.8, (1.78, 50)),
    (18.934, 9.57, None),  # 10
    (43.123, 2.0, (1.8294, 45)),
    (15.497, 7.0, (1.7549, 26)),
    (-225.113, 2.65, None),
    (105.224, 9.81, (1.4892, 70.2)),
    (-13.547, 1.2, (1.85, 23)),  # 15
    (-17.952, 4.55, None),
    (-21.783, 1.2, (1.885, 41)),
    (-44.163, 1.0, None),
    (0.0, 1.0, None),  # 19: stop
    (25.752, 8.64, (1.6062, 40.5)),  # 20
    (423.392, 1.26, (1.923, 20.8)),
    (34.571, 0.98, None),
    (-354.07, 1.2, (1.8821, 38.6)),
    (20.618, 0.64, (1.6355, 22.7)),
    (33.76, 0.05, (1.5425, 29)),  # 25
    (27.565, 3.81, (1.487, 70.4)),
    (-23.397, 0.2, None),
    (53.779, 4.67, (1.6532, 57.4)),
    (-33.909, 38.48, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.9984e-06, 1.1075e-09, -4.1259e-12, 8.5543e-15),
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
