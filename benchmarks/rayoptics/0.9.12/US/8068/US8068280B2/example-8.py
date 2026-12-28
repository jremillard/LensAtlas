"""US8068280B2/example-8: camera lens, 20 elements, 14.419 mm, f/3.6. RayOptics 0.9.12.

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
EPD = 14.419 / 3.6
HALF_FIELD = 40.4346

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (82.856, 1.2, (1.84666, 23.8)),  # 1
    (61.4856, 9.1346, (1.497, 81.6)),
    (-2787.8086, 0.2, None),
    (49.4387, 6.7199, (1.497, 81.6)),
    (110.7675, 1.0, None),  # 5
    (30.9552, 0.8, (1.88267, 40.8)),
    (10.9851, 5.7037, None),
    (-62.0201, 1.2, (1.85976, 40.5)),
    (42.2707, 0.1029, None),
    (20.416, 2.8085, (1.92286, 20.9)),  # 10
    (126.2621, 3.7603, None),
    (-79.8788, 1.5284, (1.92286, 20.9)),
    (-30.9344, 0.5947, None),
    (-18.9813, 0.8, (1.88287, 40.8)),
    (44.9467, 1.3513, (1.92286, 20.9)),  # 15
    (138.8162, 15.1769, None),
    (0.0, 1.5, None),  # 17: stop
    (26.1995, 1.9862, (1.81231, 45.2)),
    (-980.8296, 0.1, None),
    (24.8186, 2.0517, (1.66588, 58.4)),  # 20
    (-869.2879, 2.5932, None),
    (-45.8069, 0.8, (1.92286, 20.9)),
    (46.3111, 0.1, None),
    (30.6021, 2.114, (1.497, 81.6)),
    (-54.3723, 2.9537, None),  # 25
    (54.725, 0.8, (1.74728, 51.2)),
    (31.3323, 2.3599, (1.5665, 69)),
    (-26.9919, 2.0675, None),
    (-56.6387, 1.3367, (1.84666, 23.8)),
    (-28.8526, 0.8, (1.81159, 45.3)),  # 30
    (109.7497, 5.0503, None),
    (77.5399, 2.0869, (1.62538, 35.6)),
    (-38.553, 0.8975, None),
    (-17.3364, 0.8, (1.88289, 40.8)),
    (-68.3179, 0.1, None),  # 35
    (41.6317, 1.6549, (1.65233, 32.6)),
    (214.4634, 11.1733, None),
    (0.0, 4.2, (1.5168, 64.2)),
    (0.0, 1.00676, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.55711e-05, 5.12022e-08, -2.29523e-09, 1.12839e-11),
    16: (0.0, -1.0223e-05, 2.34863e-08, -1.21507e-09, 2.211e-11),
    26: (0.0, -6.08663e-05, -1.02979e-07, -1.95916e-10, 6.5758e-12),
    31: (0.0, -1.2076e-05, -2.6394e-07, 7.32088e-09, -8.30305e-11),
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
