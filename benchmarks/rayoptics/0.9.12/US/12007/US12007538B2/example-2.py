"""US12007538B2/example-2: camera lens, 14 elements, 35 mm, f/1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 35 / 1.42
HALF_FIELD = 31.72

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (393.973, 1.8, (1.76146, 26.7)),  # 1
    (30.0, 4.41, None),
    (57.234, 9.0, (2.0007, 26.5)),
    (-104.06, 1.5, (1.52585, 72.5)),
    (103.589, 5.0, None),  # 5
    (-93.404, 1.5, (1.63578, 26.8)),
    (95.714, 5.0, None),
    (59.637, 5.0, (1.71691, 55.3)),
    (-1450.385, 5.0, None),
    (-36.652, 2.0, (1.61431, 30.7)),  # 10
    (66.957, 9.03, (1.71319, 55.5)),
    (-46.814, 5.0, None),
    (0.0, 1.5, None),  # 13: stop
    (32.143, 9.23, (1.75174, 49.8)),
    (-240.936, 0.1, None),  # 15
    (39.77, 3.66, (1.95906, 17.5)),
    (76.257, 1.5, (1.86401, 24.2)),
    (30.0, 12.53, None),
    (-27.809, 1.5, (1.86215, 24.2)),
    (1178.548, 0.1, None),  # 20
    (72.545, 6.87, (1.72916, 54.7)),
    (-23.987, 2.0, None),
    (-41.194, 5.0, (1.43855, 92.4)),
    (-22.027, 0.73, None),
    (-29.463, 1.5, (2.001, 29.1)),  # 25
    (-195.679, 10.8, None),
    (0.0, 1.6, (1.51633, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 1.3789e-06, -9.06512e-10, -1.68467e-13, -8.20139e-15),
    18: (0.0, 9.15855e-06, 1.25831e-08, 1.12976e-10, 0.0),
    21: (0.0, -7.22718e-06, 4.44789e-08, 0.0, 0.0),
    22: (0.0, 1.39011e-05, 8.18237e-09, 1.22363e-10, 0.0),
    25: (1.73774, -8.5368e-07, -3.99618e-10, -1.10778e-12, 0.0),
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
