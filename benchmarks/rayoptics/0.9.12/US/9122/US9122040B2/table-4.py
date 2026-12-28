"""US9122040B2/table-4: wide-angle lens, 12 elements, 4.28 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 4.28 / 1.4
HALF_FIELD = 50.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.155, 2.0, (1.7433, 49.3)),  # 1
    (10.653, 9.683, None),
    (52.398, 1.2, (1.83481, 42.7)),
    (8.057, 2.292, None),
    (27.93, 3.725, (1.76182, 26.6)),  # 5
    (-12.554, 1.2, (1.618, 63.4)),
    (64.216, 2.49, None),
    (-10.2, 1.2, (1.92286, 20.9)),
    (-17.579, 0.05, None),
    (182.905, 4.465, (1.48749, 70.4)),  # 10
    (-10.556, 0.264, None),
    (14.453, 3.202, (1.70154, 41.2)),
    (-119.41, 1.8, None),
    (0.0, 3.755, None),  # 14: stop
    (-9.413, 0.8, (1.6727, 32.2)),  # 15
    (6.823, 3.121, (1.497, 81.6)),
    (-32.893, 0.1, None),
    (15.69, 4.228, (1.85135, 40.1)),
    (-11.315, 0.8, None),
    (30.711, 0.8, (1.90366, 31.3)),  # 20
    (6.671, 3.879, (1.48749, 70.4)),
    (-26.371, 3.5, None),
    (0.0, 1.1, (1.51633, 64.1)),
    (0.0, 2.425141, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.523e-05, -1.923e-07, 6.168e-10, 4.222e-13),
    2: (0.0, -4.548e-05, -3.101e-07, -4.656e-09, 0.0),
    18: (0.0, -1.886e-04, -4.69e-07, 3.141e-08, 0.0),
    19: (0.0, 1.764e-04, -3.255e-06, 3.383e-08, 0.0),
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
