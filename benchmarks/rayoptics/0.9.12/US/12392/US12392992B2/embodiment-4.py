"""US12392992B2/embodiment-4: wide-angle lens, 8 elements, 5.319 mm, f/1.44. RayOptics 0.9.12.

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
EPD = 5.319 / 1.44
HALF_FIELD = 62.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.8578, 1.6966, (1.81055, 41.1)),  # 1
    (2.6862, 3.1061, None),
    (-27.9306, 0.6092, (1.70154, 41.2)),
    (8.5098, 1.1645, None),
    (10.3243, 4.1278, (1.95375, 32.3)),  # 5
    (-17.1578, 2.3535, None),
    (0.0, 0.2371, None),  # 7: stop
    (71.0055, 4.4556, (1.59282, 68.6)),
    (-4.4585, 0.005, (1.56732, 42.8)),
    (-4.4585, 0.6585, (1.92286, 20.9)),  # 10
    (-8.9471, 0.5317, None),
    (9.8382, 4.9991, (1.8042, 46.5)),
    (-17.3689, 1.2438, None),
    (-10.6875, 2.2095, (1.80518, 25.5)),
    (-69.2891, 2.467733, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.460947, -1.94353e-03, -1.08387e-04, 4.91796e-06, -9.02563e-08, 4.53987e-10),
    2: (-0.990859, -1.56624e-03, -2.34822e-04, 1.77182e-05, -3.45447e-07, 0.0),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
