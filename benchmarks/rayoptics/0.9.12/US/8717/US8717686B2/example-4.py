"""US8717686B2/example-4: camera lens, 11 elements, 31 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 31 / 1.84
HALF_FIELD = 35.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.8755, 1.5, (1.7725, 49.61)),  # 1
    (24.347, 6.4422, None),
    (46.88, 1.5, (1.7725, 49.61)),
    (30.0, 0.1, (1.5205, 50.97)),
    (28.1565, 10.0, None),  # 5
    (39.4043, 6.0, (1.83481, 42.76)),
    (799.7751, 1.3, (1.51823, 58.82)),
    (50.6325, 11.3148, None),
    (34.7711, 5.7076, (1.804, 46.58)),
    (-127.3217, 4.2607, None),  # 10
    (0.0, 1.8217, None),  # 11: stop
    (311.4924, 1.2, (1.58144, 40.98)),
    (50.7052, 5.0, None),
    (-23.2205, 1.4, (1.78472, 25.64)),
    (45.6877, 4.0, (1.59319, 67.9)),  # 15
    (-102.0531, 0.5, None),
    (224.5463, 3.3243, (1.7725, 49.62)),
    (-72.9478, 1.1, None),
    (-271.1411, 4.5, (1.804, 46.6)),
    (-28.5408, 40.081081, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.78292e-06, -3.64587e-09, -1.01198e-11, 3.37967e-15),
    18: (0.0, 1.43983e-05, 6.14666e-11, 0.0, 0.0),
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
