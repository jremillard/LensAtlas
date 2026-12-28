"""US11262563B2/example-2: camera lens, 8 elements, 23.553 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 23.553 / 2.2
HALF_FIELD = 30.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.86309, 0.91, (1.66603, 32.43)),  # 1
    (10.503, 2.77, (1.883, 39.22)),
    (62.88959, 0.8, None),
    (0.0, 6.6, None),  # 4: stop
    (-11.21771, 0.53, (1.81668, 24.17)),  # 5
    (39.06256, 4.233, (1.883, 39.22)),
    (-18.72483, 0.2, None),
    (36.26884, 5.8, (1.8061, 40.73)),
    (-25.62334, 1.05, None),
    (149.93212, 2.2, (1.51633, 64.06)),  # 10
    (58.82042, 6.171, None),
    (-13.34841, 0.6, (1.53, 49.37)),
    (-864.65562, 0.12, None),
    (79.35941, 2.0, (1.73227, 57.41)),
    (0.0, 2.512, None),  # 15
    (0.0, 1.3, (1.5168, 64.2)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 1.6705793e-05, 5.1939541e-07, -6.2527373e-09, -3.2429676e-11, 2.2492654e-12, -2.6464418e-14, 7.9958127e-17, 5.4706112e-19, -3.1850412e-21),
    9: (0.0, 7.827548e-05, -1.6517835e-07, 1.2406097e-09, 9.0642044e-12, 3.0987069e-14, -1.4961496e-15, 2.6318927e-18, 2.1442625e-19, -1.4836551e-21),
    10: (0.0, 3.3793623e-05, -1.815253e-06, 1.8048115e-08, -4.6946102e-11, 1.0605989e-13, -8.5634348e-15, 1.8405033e-16, -1.0905465e-18, 1.1326509e-21),
    11: (0.0, -1.6845284e-05, -1.5047041e-06, 2.1174211e-08, -1.0806345e-10, -4.047275e-13, 6.4755033e-15, 6.3886866e-17, -7.4471571e-19, 1.665625e-21),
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
# From surface 15, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
