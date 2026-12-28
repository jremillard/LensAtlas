"""US11703666B2/embodiment-3: wide-angle lens, 6 elements, 5.329 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 5.329 / 1.6
HALF_FIELD = 63.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.2, 1.06, (1.8513, 40.1)),  # 1
    (3.413, 2.206, None),
    (-17.85, 6.2, (1.8081, 22.76)),
    (-10.35, 0.184, None),
    (0.0, 2.512, None),  # 5: stop
    (13.875, 3.73, (1.592, 67.02)),
    (-8.204, 0.15, None),
    (17.26, 3.0, (1.7725, 49.61)),
    (-9.88, 0.7, (1.8081, 22.69)),
    (7.81, 2.565, None),  # 10
    (14.281, 3.49, (1.8513, 40.1)),
    (-499.513, 1.0, None),
    (0.0, 0.9, (1.5163, 64.15)),
    (0.0, 2.304, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.56465, -4.6442e-03, 2.2679e-04, -6.2466e-06, 7.437e-08),
    2: (-3.5828, 3.4297e-03, -2.692e-04, 3.0042e-05, -8.9093e-07),
    6: (0.19441, -2.9544e-04, -8.123e-06, 3.5242e-07, -1.5261e-08),
    7: (-0.04308, 2.2795e-04, -4.6133e-06, 2.5449e-07, -1.0877e-08),
    11: (-0.096812, -5.77e-04, 2.1224e-06, -6.8277e-07, 2.3953e-08),
    12: (-0.00033333, -1.2341e-03, 1.2296e-05, -3.2676e-07, 1.0563e-08),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
