"""US9753250B2/example-4: wide-angle lens, 9 elements, 20 mm, f/2.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 20 / 2.12
HALF_FIELD = 50.24

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (36.966, 1.5, (1.48749, 70.23)),  # 1
    (15.651, 9.92, None),
    (104.705, 1.5, (1.497, 81.54)),
    (18.178, 10.02, None),
    (34.233, 3.11, (1.85135, 40.1)),  # 5
    (139.362, 8.13, None),
    (-49.466, 1.88, (1.76182, 26.52)),
    (64.5, 4.76, (1.72916, 54.68)),
    (-26.988, 0.15, None),
    (28.752, 3.12, (1.59282, 68.63)),  # 10
    (-233.242, 1.0, None),
    (0.0, 4.0, None),  # 12: stop
    (122.104, 1.2, (1.58313, 59.38)),
    (26.218, 8.59, None),
    (43.419, 6.98, (1.59201, 67.02)),  # 15
    (-18.095, 0.15, None),
    (-54.413, 1.5, (1.68893, 31.07)),
    (42.963, 16.98, None),
    (0.0, 2.5, (1.51633, 64.14)),
    (0.0, 1.0, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    10: (0.0, -1.12227e-05, -1.25078e-08),
    13: (0.0, 7.46022e-05, -4.51838e-07),
    14: (0.0, 8.01658e-05, -3.53851e-07),
    15: (0.0, -3.48893e-05, 0.0),
    16: (0.0, 2.30001e-05, -4.45709e-08),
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
