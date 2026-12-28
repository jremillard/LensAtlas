"""US8896941B2/table-6: camera lens, 5 elements, 23.65 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 23.65 / 2.92
HALF_FIELD = 31.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.5132, 1.49, (1.6779, 54.89)),  # 1
    (7.9969, 0.75, None),
    (9.8164, 3.07, (1.816, 46.62)),
    (26.4969, 0.58, None),
    (0.0, 3.23, None),  # 5
    (0.0, 2.6794, None),  # 6: stop
    (0.0, 2.65, None),
    (-7.7711, 1.49, (1.8081, 22.76)),
    (-30.7203, 5.04, (1.816, 46.62)),
    (-11.2008, 0.33, None),  # 10
    (32.356, 5.14, (1.6691, 55.42)),
    (-46.7559, 13.397, None),
    (0.0, 1.66, (1.51633, 64.14)),
    (0.0, 2.49, None),
    (0.0, 3.1, (1.51633, 64.14)),  # 15
    (0.0, 0.66, None),
    (0.0, 1.16, (1.51633, 64.14)),
    (0.0, 0.83, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.2502, 7.1979e-04, -8.7714e-06, 1.8061e-07, -1.6854e-09),
    12: (2.4098, 3.2772e-05, -2.7331e-08, 1.4554e-10, -6.2922e-13),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
