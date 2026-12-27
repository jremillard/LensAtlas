"""US11714260B2/example-3: camera lens, 11 elements, 24.72 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 24.72 / 1.85
HALF_FIELD = 41.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (352.223, 1.57, (1.51633, 64.1)),  # 1
    (16.734, 15.32, None),
    (32.834, 3.88, (1.91082, 35.3)),
    (-101.361, 2.45, None),
    (-173.026, 3.85, (1.90043, 37.4)),  # 5
    (-20.106, 1.0, (1.72825, 28.5)),
    (92.116, 2.92, None),
    (0.0, 3.4, None),  # 8: stop
    (70.143, 1.65, (1.6779, 55.3)),
    (-252.397, 3.51, None),  # 10
    (-15.958, 1.0, (1.85478, 24.8)),
    (71.9, 3.99, (1.497, 81.5)),
    (-28.609, 0.15, None),
    (162.276, 5.15, (1.91082, 35.3)),
    (-27.659, 0.15, None),  # 15
    (-83.02, 2.5, (1.5311, 55.9)),
    (-48.642, 2.56, None),
    (-79.703, 2.09, (1.72916, 54.7)),
    (-45.71, 10.3, None),
    (-24.031, 2.55, (1.51742, 52.4)),  # 20
    (-44.953, 11.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, 1.70126e-05, -2.50325e-09, 1.03885e-10, -5.41918e-13, 1.15952e-15),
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
