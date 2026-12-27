"""US8670194B2/embodiment-6: camera lens, 8 elements, 13.669 mm, f/2.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 13.669 / 2.58
HALF_FIELD = 38.8794

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.823, 0.7, (1.523, 70.1)),  # 1
    (7.9911, 4.8229, None),
    (-8.9782, 0.45, (1.8061, 33.3)),
    (-24.0973, 0.2, None),
    (19.0965, 2.3401, (1.8047, 41)),  # 5
    (-11.7632, -0.2, None),
    (0.0, 5.1963, None),  # 7: stop
    (0.0, 1.8598, None),
    (-5.9431, 0.45, (1.84666, 23.8)),
    (-24.3314, 0.01, (1.56732, 42.8)),  # 10
    (-24.3314, 2.7698, (1.7725, 49.6)),
    (-7.431, 0.2, None),
    (119.2595, 2.761, (1.80359, 40.8)),
    (-15.0188, 1.6702, None),
    (-16.5468, 0.5, (1.84666, 23.8)),  # 15
    (-26.1694, 14.468855, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -5.7e-06, -3.23e-06, 1.68e-07, -2.82e-09),
    6: (0.0, 1.44e-04, 4.69e-06, -3.93e-07, 1.19e-08),
    14: (0.0, 7.94e-05, 2.04e-07, -2.42e-09, 3.89e-11),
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
