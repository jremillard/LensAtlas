"""US12724252B2/example-4: wide-angle lens, 11 elements, 18.4 mm, f/5.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 18.4 / 5.71
HALF_FIELD = 50.285

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (71.036, 1.2, (1.69343, 53.3)),  # 1
    (7.423, 3.005, None),
    (13.478, 1.0, (1.49782, 82.57)),
    (8.024, 2.676, (1.741855, 43.59)),
    (19.0, 6.923, None),  # 5
    (0.0, 0.5, None),  # 6: stop
    (15.28, 1.627, (1.496997, 81.61)),
    (-33.66, 0.2, None),
    (14.812, 0.9, (1.85, 27.03)),
    (8.658, 1.596, (1.90043, 37.37)),  # 10
    (17.168, 1.207, None),
    (41.24, 2.803, (1.496997, 81.61)),
    (-7.645, 0.9, (1.587634, 41.38)),
    (-37.583, 0.5, None),
    (-447.785, 1.941, (1.531131, 55.75)),  # 15
    (-166.952, 3.156, None),
    (-10.496, 1.2, (1.882023, 37.22)),
    (-18.856, 5.855, None),
    (162.352, 3.705, (1.90043, 37.37)),
    (-78.975, 8.610126, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0, -5.3759e-06, -3.218e-07, 1.9522e-09, -3.2146e-12),
    2: (-0.308, 2.461e-05, -2.1145e-07, -1.042e-08, -1.1155e-10),
    15: (0.0, 2.4812e-04, -1.1561e-05, 6.9825e-07, -8.7384e-09),
    16: (0.0, 3.225e-04, -1.5148e-05, 3.7657e-07, -3.0591e-10),
    17: (1.0, 2.4715e-04, -1.5123e-05, 1.3715e-07, -3.6625e-09),
    18: (1.0, 2.5191e-04, -8.2472e-06, 1.136e-07, -3.958e-10),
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
