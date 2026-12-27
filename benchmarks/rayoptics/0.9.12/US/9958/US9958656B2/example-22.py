"""US9958656B2/example-22: wide-angle lens, 18 elements, 7.14 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 7.14 / 2.88
HALF_FIELD = 57.365

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.0, 2.7, (1.72916, 54.68)),  # 1
    (23.0, 5.82, None),
    (18.616, 3.0, (1.6935, 53.18)),
    (8.735, 7.34, None),
    (25.165, 1.5, (1.83481, 42.73)),  # 5
    (13.5, 8.18, None),
    (-33.282, 1.15, (1.437, 95.1)),
    (38.702, 0.15, None),
    (28.445, 4.13, (1.883, 40.76)),
    (-197.232, 22.61, None),  # 10
    (31.568, 0.7, (1.91082, 35.25)),
    (12.768, 3.6, (1.64769, 33.79)),
    (-158.303, 1.5, None),
    (0.0, 4.67, None),  # 14: stop
    (76.82, 2.23, (1.603, 65.44)),  # 15
    (-24.516, 0.15, None),
    (-51.221, 0.7, (1.90366, 31.32)),
    (31.308, 0.1, None),
    (25.736, 2.0, (1.8081, 22.76)),
    (276.287, 1.8, None),  # 20
    (-113.365, 0.75, (1.91082, 35.25)),
    (38.04, 2.99, None),
    (15.068, 2.89, (1.55332, 71.68)),
    (83.964, 0.16, None),
    (17.947, 0.7, (1.788, 47.37)),  # 25
    (10.3, 4.8, (1.497, 81.61)),
    (89.426, 0.15, None),
    (27.065, 4.78, (1.437, 95.1)),
    (-16.156, 0.48, None),
    (-42.801, 1.14, (1.6935, 53.21)),  # 30
    (21.308, 4.46, (1.437, 95.1)),
    (-16.301, 0.0, None),
    (-16.301, 1.02, (1.58313, 59.38)),
    (-71.361, 15.73, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.75, -2.98949e-05, 1.35148e-07, -5.04561e-10, 1.0366e-12, -9.63544e-16),
    4: (-0.872, -1.42375e-05, 2.22844e-07, -1.43145e-09, 5.15792e-12, -2.08995e-14),
    23: (0.0, -1.46372e-06, 2.01907e-07, 1.08339e-09, 3.63691e-11, -4.4041e-14),
    24: (0.0, 5.63308e-05, 3.80425e-07, 2.67981e-09, 3.93847e-11, 0.0),
    34: (0.0, 1.20535e-04, 6.0085e-07, -4.19104e-09, 1.12503e-10, -7.93015e-13),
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
