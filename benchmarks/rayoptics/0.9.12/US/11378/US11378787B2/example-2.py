"""US11378787B2/example-2: camera lens, 9 elements, 41.92 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 41.92 / 1.85
HALF_FIELD = 27.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-96.518, 4.0, (1.85896, 22.7)),  # 1
    (115.425, 0.26, None),
    (104.134, 3.35, (1.48749, 70.2)),
    (20.842, 7.1, (1.8061, 40.9)),
    (-51.757, 1.91, None),  # 5
    (0.0, 9.47, None),  # 6: stop
    (-31.785, 2.96, (1.53775, 74.7)),
    (-13.58, 2.96, (1.69895, 30.1)),
    (139.915, 2.0, None),
    (-135.726, 1.79, (1.883, 40.8)),  # 10
    (-37.333, 0.36, None),
    (-399.907, 2.33, (1.883, 40.8)),
    (-39.544, 0.87, None),
    (-659.641, 3.12, (2.0033, 28.3)),
    (-89.073, 12.05, None),  # 15
    (-35.181, 3.0, (1.71736, 29.5)),
    (-579.717, 13.97, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 1.11348e-05, -6.54297e-09, 1.45473e-10, -3.78548e-13, 6.79599e-16),
    16: (0.0, -4.25646e-06, 7.76315e-08, -4.15916e-10, 1.07574e-12, -1.00091e-15),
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
