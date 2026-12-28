"""US11467385B2/example-7: camera lens, 13 elements, 100 mm, f/2.92. RayOptics 0.9.12.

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
EPD = 100 / 2.92
HALF_FIELD = 12.21

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.145, 5.0, (1.43875, 94.9)),  # 1
    (-681.596, 2.0, (1.65412, 39.7)),
    (60.273, 14.84, None),
    (41.198, 5.9, (1.883, 40.8)),
    (-591.996, 0.11, None),  # 5
    (48.387, 1.11, (1.963, 24.1)),
    (24.644, 7.2, (1.59522, 67.7)),
    (-440.997, 0.82, None),
    (-262.028, 1.11, (1.6516, 58.5)),
    (16.355, 4.56, (1.8081, 22.8)),  # 10
    (27.78, 3.29, None),
    (0.0, 0.36, None),
    (0.0, 0.79, None),  # 13: stop
    (-406.85, 0.8, (1.618, 63.3)),
    (46.406, 14.96, None),  # 15
    (105.635, 1.38, (1.85896, 22.7)),
    (24.111, 8.22, (1.8919, 37.1)),
    (-39.767, 1.46, None),
    (103.411, 1.18, (1.963, 24.1)),
    (32.474, 14.43, None),  # 20
    (-25.796, 4.5, (1.9165, 31.6)),
    (-78.407, 0.19, None),
    (-323.723, 8.89, (1.72825, 28.5)),
    (-29.595, 29.07, None),
    (0.0, 1.5, (1.51633, 64.1)),  # 25
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -2.44854e-06, -1.4586e-09, -3.67049e-12),
    16: (0.0, -8.81694e-06, -2.05356e-09, -7.4775e-12),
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[23:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
