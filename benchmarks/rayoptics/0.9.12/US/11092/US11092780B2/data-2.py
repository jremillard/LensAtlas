"""US11092780B2/data-2: camera lens, 14 elements, 86.49 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 86.49 / 1.24
HALF_FIELD = 14.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (71.115, 15.69, (1.618, 63.4)),  # 1
    (-152.895, 3.0, (1.72047, 34.7)),
    (113.337, 15.35, None),
    (65.863, 5.62, (1.92286, 20.9)),
    (132.242, 0.3, None),  # 5
    (40.939, 11.07, (1.497, 81.5)),
    (212.154, 6.75, None),
    (77.288, 2.5, (1.85478, 24.8)),
    (28.272, 10.51, None),
    (0.0, 4.47, None),  # 10: stop
    (-88.71, 1.5, (1.85478, 24.8)),
    (35.954, 8.92, (1.883, 40.8)),
    (-70.824, 2.52, None),
    (-48.997, 1.7, (1.54072, 47.2)),
    (57.367, 1.0, (1.60401, 29.8)),  # 15
    (78.562, 6.96, (1.95375, 32.3)),
    (-75.388, 1.95, None),
    (205.477, 7.0, (1.95375, 32.3)),
    (-47.148, 2.2, (1.62004, 36.3)),
    (100.153, 5.3, None),  # 20
    (-52.471, 1.65, (1.68893, 31.1)),
    (245.99, 0.2, None),
    (97.12, 3.8, (1.90043, 37.4)),
    (-730.839, 12.23, None),
    (0.0, 2.3, (1.51633, 64.1)),  # 25
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -2.32991e-06, -2.41632e-10, 2.73963e-13),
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
