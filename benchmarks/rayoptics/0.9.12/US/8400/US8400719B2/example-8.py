"""US8400719B2/example-8: camera lens, 9 elements, 16.194 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 16.194 / 1.7
HALF_FIELD = 34.3196

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (39.6284, 3.8132, (1.89196, 36)),  # 1
    (-1570.5598, 0.2938, None),
    (-349.3441, 1.0, (1.48749, 70.4)),
    (16.7996, 12.6185, None),
    (0.0, 6.1546, None),  # 5: stop
    (-8.1986, 0.7, (1.76201, 26.4)),
    (52.3484, 0.01, (1.56732, 42.8)),
    (52.3484, 3.9603, (1.883, 40.8)),
    (-12.5397, 0.2, None),
    (22.3968, 5.6346, (1.883, 40.8)),  # 10
    (-25.7974, 0.01, (1.56732, 42.8)),
    (-25.7974, 0.7, (1.65766, 32.1)),
    (23.3264, 1.7209, None),
    (32.6943, 3.1842, (1.72916, 54.7)),
    (-43.5549, 16.509828, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -2.09332e-05, -2.18855e-07, 9.61996e-10),
    15: (-1.0, 4.01307e-05, -2.61765e-07, 2.2031e-09),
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
