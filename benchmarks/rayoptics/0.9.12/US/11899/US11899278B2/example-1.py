"""US11899278B2/example-1: telephoto lens, 13 elements, 130.95 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 130.95 / 1.85
HALF_FIELD = 9.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (67.6359, 8.6799, (1.61997, 63.88)),  # 1
    (181.1834, 0.4, None),
    (54.6341, 11.4782, (1.437, 95.1)),
    (233.0436, 1.8824, None),
    (208.5222, 2.65, (1.72047, 34.71)),  # 5
    (41.4576, 0.3, None),
    (42.3083, 11.5, (1.59282, 68.63)),
    (276.9603, 0.4, None),
    (71.084, 5.5858, (1.58313, 59.38)),
    (181.156, 3.0, None),  # 10
    (122.3523, 3.1014, (1.95906, 17.47)),
    (473.0091, 1.9, (1.7725, 49.62)),
    (34.4892, 5.9178, None),
    (294.4306, 1.6, (1.72916, 54.67)),
    (94.0758, 17.088, None),  # 15
    (0.0, 12.6914, None),  # 16: stop
    (79.1944, 1.25, (1.74077, 27.76)),
    (42.8515, 5.5, (1.61997, 63.88)),
    (-85.5729, 11.964, None),
    (-692.7243, 9.1465, (1.8061, 33.27)),  # 20
    (-38.95, 1.29, (1.51742, 52.15)),
    (278.8445, 5.0, None),
    (-51.8751, 1.28, (1.8919, 37.13)),
    (-292.7369, 17.8946, None),
    (0.0, 2.5, (1.5168, 64.2)),  # 25
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.343732e-06, -3.875437e-10, -7.218747e-14, 1.266821e-16),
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
