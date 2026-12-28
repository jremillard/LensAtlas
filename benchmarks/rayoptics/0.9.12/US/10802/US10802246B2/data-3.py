"""US10802246B2/data-3: camera lens, 11 elements, 48.5 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 48.5 / 1.85
HALF_FIELD = 24.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (95.041, 1.0, (1.8081, 22.8)),  # 1
    (38.945, 1.48, None),
    (59.345, 3.61, (1.8515, 40.8)),
    (-330.015, 4.05, None),
    (-95.39, 1.3, (1.51742, 52.4)),  # 5
    (21.646, 5.57, (1.8515, 40.8)),
    (104.652, 9.09, None),
    (0.0, 8.29, None),  # 8: stop
    (53.28, 2.56, (1.6968, 55.5)),
    (-270.589, 3.86, None),  # 10
    (-34.319, 1.3, (1.58313, 59.4)),
    (92.703, 0.94, None),
    (-789.653, 7.71, (1.883, 40.8)),
    (-19.809, 1.0, (1.85478, 24.8)),
    (361.328, 4.16, None),  # 15
    (499.288, 7.5, (1.8515, 40.8)),
    (-33.275, 0.95, None),
    (260.676, 3.54, (1.788, 47.4)),
    (-101.202, 9.59, None),
    (-46.494, 1.7, (1.5927, 35.3)),  # 20
    (100.606, 15.796132, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.85554e-05, -1.50488e-08, -5.66749e-11, 2.00278e-13),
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
