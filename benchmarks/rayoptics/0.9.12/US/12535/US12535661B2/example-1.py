"""US12535661B2/example-1: camera lens, 8 elements, 12.393 mm, f/1.3. RayOptics 0.9.12.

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
EPD = 12.393 / 1.3
HALF_FIELD = 32.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-13.23, 0.65, (1.56732, 42.8)),  # 1
    (-556.432, 0.1, None),
    (12.115, 1.63, (2.001, 29.1)),
    (23.466, 1.6, None),
    (0.0, -0.5, None),  # 5: stop
    (14.904, 2.4, (1.76802, 49.2)),
    (-23.793, 0.1, None),
    (91.141, 3.69, (1.83481, 42.7)),
    (-9.345, 0.46, (1.95906, 17.5)),
    (26.563, 0.86, None),  # 10
    (-51.0, 0.49, (1.51742, 52.4)),
    (11.704, 3.89, (2.001, 29.1)),
    (-30.167, 3.37, None),
    (-19.774, 1.2, (1.5311, 55.9)),
    (15.005, 0.88, None),  # 15
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.43, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.13433e-04, -1.86886e-07, -1.33697e-08, 0.0, 0.0),
    7: (0.0, 1.63863e-04, -1.05546e-06, -2.97841e-09, 0.0, 0.0),
    14: (0.0, -3.79721e-03, 8.71603e-05, -7.64087e-07, -1.93734e-08, 4.17224e-10),
    15: (0.0, -2.85274e-03, 7.79552e-05, -1.39826e-06, 1.42733e-08, -6.07417e-11),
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
