"""US10802246B2/data-2: camera lens, 11 elements, 34.528 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 34.528 / 1.85
HALF_FIELD = 32.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-900.253, 1.0, (1.8081, 22.8)),  # 1
    (32.961, 2.61, None),
    (128.53, 2.84, (2.00069, 25.5)),
    (-85.228, 6.2, None),
    (-55.357, 1.3, (1.51742, 52.4)),  # 5
    (18.269, 5.79, (1.90043, 37.4)),
    (-463.005, 4.28, None),
    (0.0, 3.03, None),  # 8: stop
    (59.088, 2.09, (1.6968, 55.5)),
    (-900.142, 3.73, None),  # 10
    (-37.39, 1.3, (1.58313, 59.4)),
    (-57.954, 0.47, None),
    (-99.383, 5.42, (1.883, 40.8)),
    (-12.804, 1.0, (1.85478, 24.8)),
    (76.703, 6.93, None),  # 15
    (485.755, 7.4, (1.90043, 37.4)),
    (-30.773, 0.95, None),
    (-456.823, 3.38, (1.7725, 49.6)),
    (-63.996, 9.76, None),
    (-31.886, 1.7, (1.64769, 33.8)),  # 20
    (-352.044, 12.005101, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -4.0593e-05, -8.25628e-08, -1.52011e-10, -1.03595e-12),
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
