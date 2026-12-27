"""US11714260B2/example-4: wide-angle lens, 11 elements, 20.5 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 20.5 / 1.85
HALF_FIELD = 46.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (67.195, 1.57, (1.48749, 70.2)),  # 1
    (18.918, 7.01, None),
    (105.995, 1.5, (1.48749, 70.2)),
    (25.853, 14.19, None),
    (29.535, 4.41, (1.90043, 37.4)),  # 5
    (-40.982, 1.0, (1.8, 29.8)),
    (-398.457, 6.44, None),
    (0.0, 2.93, None),  # 8: stop
    (96.281, 1.33, (1.7725, 49.6)),
    (-501.436, 2.99, None),  # 10
    (-19.791, 1.0, (1.85478, 24.8)),
    (31.208, 4.04, (1.497, 81.5)),
    (-38.215, 0.15, None),
    (99.997, 3.68, (1.58313, 59.4)),
    (-55.869, 0.45, None),  # 15
    (418.363, 5.3, (1.8515, 40.8)),
    (-28.156, 1.5, None),
    (-110.776, 1.87, (1.83481, 42.7)),
    (-57.108, 10.5, None),
    (-23.854, 1.57, (1.51742, 52.4)),  # 20
    (-72.046, 11.52, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -1.52854e-05, -2.71853e-08, -4.82286e-10, 0.0, 0.0),
    15: (0.0, 1.02317e-05, -5.45429e-08, -1.79351e-10, -8.19774e-13, -9.61042e-16),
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
