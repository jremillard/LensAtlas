"""US12360339B2/embodiment-2: wide-angle lens, 9 elements, 14.28 mm, f/2.91. RayOptics 0.9.12.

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
EPD = 14.28 / 2.91
HALF_FIELD = 51.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.173, 1.2, (1.59522, 67.7)),  # 1
    (9.96, 4.83, None),
    (22.509, 1.0, (1.497, 81.5)),
    (7.529, 1.81, None),
    (57.731, 1.65, (1.9165, 31.6)),  # 5
    (-98.374, 3.25, None),
    (0.0, 1.8, None),  # 7: stop
    (64.342, 6.53, (1.883, 40.8)),
    (-7.326, 0.91, (2.00069, 25.5)),
    (-12.387, 3.52, None),  # 10
    (-19.745, 0.92, (1.69895, 30.1)),
    (23.747, 5.1, (1.497, 81.5)),
    (-27.013, 1.44, None),
    (-29.866, 2.1, (1.5311, 55.9)),
    (-17.802, 6.34, None),  # 15
    (-62.773, 4.14, (1.64, 60.1)),
    (-26.587, 10.97, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    14: (0.0, -2.738441e-05, -3.88135e-07, 2.67267e-08, -4.37155e-10, 2.30061e-12, -5.75662e-15),
    15: (0.0, 7.95764e-05, -3.58079e-07, 2.89945e-08, -3.41257e-10, 1.23584e-12, -2.30241e-16),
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
