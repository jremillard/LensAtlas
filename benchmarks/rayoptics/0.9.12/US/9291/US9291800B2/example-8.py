"""US9291800B2/example-8: wide-angle lens, 8 elements, 3.04 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 3.04 / 1.44
HALF_FIELD = 47.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.29, 1.2, (1.585, 30)),  # 1
    (18.09, 1.08, None),
    (9.748, 0.8, (1.7725, 49.6)),
    (5.255, 1.19, None),
    (5.981, 0.8, (1.6935, 53.2)),  # 5
    (2.585, 5.11, None),
    (28.63, 1.7, (2.001, 29.1)),
    (-13.722, 2.72, None),
    (0.0, 2.47, None),  # 9: stop
    (22.518, 0.8, (1.95906, 17.5)),  # 10
    (6.223, 2.66, (1.497, 81.5)),
    (-9.38, 0.1, None),
    (28.102, 1.53, (1.497, 81.5)),
    (-23.071, 0.05, None),
    (8.429, 2.14, (1.7725, 49.6)),  # 15
    (376.608, 3.97, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.51, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-1.32242, 5.20488e-04, -1.48931e-04, 1.11905e-05, -4.18229e-07, 6.39074e-09),
    6: (-0.999466, 3.58264e-03, -4.7468e-04, 4.62609e-05, -2.61091e-06, 5.95543e-08),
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
