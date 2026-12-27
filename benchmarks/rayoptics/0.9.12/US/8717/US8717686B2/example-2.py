"""US8717686B2/example-2: camera lens, 11 elements, 31.02 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 31.02 / 1.85
HALF_FIELD = 35.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (51.35, 1.5, (1.69679, 55.52)),  # 1
    (25.2423, 4.9661, None),
    (68.6565, 1.5, (1.5168, 64.11)),
    (28.1354, 0.1, (1.5205, 50.97)),
    (26.2816, 11.5436, None),  # 5
    (40.106, 3.773, (1.8348, 42.72)),
    (245.2122, 1.3, (1.51822, 58.94)),
    (55.0388, 10.2521, None),
    (35.8474, 5.4498, (1.75499, 52.31)),
    (-90.5185, 0.2911, None),  # 10
    (-1293.12, 1.3203, (1.51742, 52.31)),
    (59.5863, 2.7402, None),
    (0.0, 10.97, None),  # 13: stop
    (-21.2472, 1.402, (1.78472, 25.68)),
    (62.9942, 3.171, (1.72915, 54.66)),  # 15
    (-81.0024, 2.1794, None),
    (-55.3719, 3.3993, (1.59319, 67.9)),
    (-29.4567, 0.1, None),
    (-608.4131, 5.2751, (1.804, 46.58)),
    (-29.877, 41.120063, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.1286e-06, -6.8248e-09, 9.0137e-12, -1.546e-14),
    16: (0.0, 1.8062e-05, -5.8011e-09, 0.0, 0.0),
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
