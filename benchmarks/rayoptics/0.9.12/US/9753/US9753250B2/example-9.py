"""US9753250B2/example-9: camera lens, 10 elements, 28.84 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 28.84 / 2.06
HALF_FIELD = 39.825

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (39.464, 1.5, (1.48749, 70.23)),  # 1
    (15.079, 11.7, None),
    (-18.0, 1.5, (1.72903, 54.04)),
    (-37.07, 0.15, None),
    (72.342, 6.06, (1.741, 52.64)),  # 5
    (-18.763, 1.5, (1.76182, 26.52)),
    (-30.608, 1.92, None),
    (0.0, 1.0, None),  # 8: stop
    (1158.277, 3.61, (1.59282, 68.63)),
    (-28.727, 5.21, None),  # 10
    (111.677, 1.2, (1.58313, 59.38)),
    (24.32, 8.81, None),
    (56.848, 4.96, (1.59282, 68.63)),
    (-32.483, 0.15, None),
    (52.159, 5.48, (1.804, 46.57)),  # 15
    (-33.581, 1.5, (1.68893, 31.07)),
    (29.0, 5.74, None),
    (-34.757, 1.5, (1.51633, 64.14)),
    (-106.497, 13.01, None),
    (0.0, 2.5, (1.51633, 64.14)),  # 20
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 7.7915e-05, -3.92662e-07, 8.78688e-10),
    4: (0.0, 9.1001e-05, -3.47701e-07, 9.13868e-10),
    11: (0.0, 3.98566e-06, -8.87937e-08, 0.0),
    12: (0.0, 7.36193e-06, -8.32461e-08, 0.0),
    18: (0.0, -1.93895e-05, 0.0, 0.0),
    19: (0.0, 2.7584e-06, 0.0, 0.0),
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
