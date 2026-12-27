"""US10114200B2/example-13: wide-angle lens, 14 elements, 12.22 mm, f/1.41. RayOptics 0.9.12.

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
EPD = 12.22 / 1.41
HALF_FIELD = 46.255

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.0, 1.5, (1.6935, 53.21)),  # 1
    (13.167, 6.25, None),
    (16.098, 1.5, (1.8061, 40.92)),
    (10.905, 2.73, None),
    (54.248, 3.41, (2.001, 29.13)),  # 5
    (-75.122, 0.68, None),
    (93.731, 3.44, (2.001, 29.13)),
    (-36.465, 1.0, (1.54814, 45.79)),
    (16.566, 7.86, None),
    (-19.643, 1.2, (1.85478, 24.8)),  # 10
    (879.391, 4.0, (1.72, 43.69)),
    (-21.663, 1.38, None),
    (0.0, 0.4, None),  # 13: stop
    (104.934, 3.5, (1.91082, 35.25)),
    (-34.726, 0.4, None),  # 15
    (36.885, 5.93, (1.437, 95.1)),
    (-21.076, 1.2, (2.001, 29.13)),
    (-30.0, 4.4, None),
    (-46.884, 2.0, (1.8061, 40.88)),
    (-22.514, 0.4, None),  # 20
    (-44.553, 1.0, (1.80518, 25.42)),
    (21.983, 7.49, None),
    (40.051, 5.4, (1.6935, 53.21)),
    (-20.046, 0.4, None),
    (-42.305, 2.0, (1.84666, 23.78)),  # 25
    (-47.276, 11.35, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -2.15321e-04, 6.74789e-07, -2.02453e-09),
    4: (-1.199, -1.89475e-04, 7.86895e-07, -2.24144e-09),
    19: (0.0, -3.76948e-05, 2.87051e-08, 0.0),
    23: (0.0, -6.59625e-06, 3.3529e-09, 7.61971e-13),
    24: (0.0, 2.69835e-05, -3.17904e-08, 1.35926e-10),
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
