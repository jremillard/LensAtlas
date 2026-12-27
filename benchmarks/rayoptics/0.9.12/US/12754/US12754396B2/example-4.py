"""US12754396B2/example-4: wide-angle lens, 15 elements, 24.255 mm, f/2.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 24.255 / 2.57
HALF_FIELD = 49.451

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (38.2175, 1.5, (1.72916, 54.7)),  # 1
    (16.706, 5.6016, None),
    (25.2846, 1.5, (1.4971, 81.6)),
    (16.51, 8.8149, None),
    (-65.43, 3.0, (1.497, 81.6)),  # 5
    (32.4648, 0.01, (1.56732, 42.8)),
    (32.4648, 10.0, (1.85883, 30)),
    (-145.8206, 4.5172, None),
    (-32.8229, 1.3858, (1.92119, 24)),
    (69.9332, 0.3, None),  # 10
    (30.262, 10.0, (1.81055, 41.1)),
    (-66.5662, 0.3, None),
    (32.6277, 1.2, (1.8061, 40.7)),
    (16.9507, 0.01, (1.56732, 42.8)),
    (16.9507, 7.6424, (1.55032, 75.5)),  # 15
    (-26.4613, 0.3, None),
    (0.0, 3.1438, None),  # 17: stop
    (119.7767, 3.7752, (1.98612, 16.5)),
    (-95.9408, 0.5075, None),
    (-68.0151, 1.1013, (1.68948, 31)),  # 20
    (30.4434, 11.8047, None),
    (87.4337, 7.5669, (1.5941, 60.5)),
    (-31.7284, 6.3842, None),
    (-46.2888, 1.9279, (1.85451, 25.2)),
    (79.5184, 0.6012, None),  # 25
    (78.5429, 4.4518, (1.4971, 81.6)),
    (-67.0714, 15.8, None),
    (0.0, 1.8, (1.5168, 64.2)),
    (0.0, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 5.83677e-05, -2.93952e-07, 1.06406e-09, -1.59274e-12, 0.0),
    4: (0.0, 4.78445e-05, -3.0256e-07, -2.30155e-11, 4.95412e-12, -2.17819e-14),
    11: (0.0, 2.93102e-06, 2.75435e-08, 1.13087e-10, -1.09135e-12, 2.59004e-15),
    12: (0.0, 2.34937e-05, 3.85095e-08, 2.95715e-10, -1.44959e-12, 2.89494e-15),
    20: (0.0, -3.60797e-06, 6.21816e-08, -4.83458e-10, 1.66761e-12, 0.0),
    21: (0.0, -1.22726e-06, 5.64417e-08, -4.0715e-10, 1.11307e-12, 0.0),
    26: (0.0, -3.02665e-06, -9.2228e-09, 6.25652e-11, -1.62711e-13, 0.0),
    27: (0.0, 1.58645e-05, -1.12292e-08, 7.05748e-11, -1.5705e-13, 0.0),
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
# From surface 27, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[26:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
