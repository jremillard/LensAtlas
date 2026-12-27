"""US8717686B2/example-3: camera lens, 10 elements, 28.7 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 28.7 / 1.85
HALF_FIELD = 37.68

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.3292, 1.5, (1.72915, 54.66)),  # 1
    (22.8109, 5.5771, None),
    (35.4413, 1.5, (1.5168, 64.11)),
    (23.481, 0.2, (1.5205, 50.97)),
    (21.5311, 17.0, None),  # 5
    (37.4414, 3.3161, (1.816, 46.62)),
    (104.2195, 1.3, (1.51822, 58.94)),
    (40.6864, 10.8827, None),
    (35.8877, 5.2516, (1.69679, 55.52)),
    (-232.6661, 5.9928, None),  # 10
    (0.0, 5.0287, None),  # 11: stop
    (31.906, 1.3, (1.75519, 27.51)),
    (27.2893, 5.6256, None),
    (-25.1103, 1.4, (1.78472, 25.68)),
    (30.2467, 5.0249, (1.80332, 41.71)),  # 15
    (-69.5995, 0.1, None),
    (160.9651, 5.4531, (1.8061, 40.94)),
    (-31.3476, 38.900057, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -5.6948e-06, -3.2588e-08, 6.9827e-11, -2.503e-13),
    16: (0.0, 1.278e-05, 8.5592e-09, 0.0, 0.0),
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
