"""US10379325B2/example-1: camera lens, 13 elements, 24.47 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 24.47 / 1.45
HALF_FIELD = 41.48

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (36.474, 1.9, (1.84666, 23.78)),  # 1
    (21.323, 8.38, None),
    (112.438, 2.4, (1.58313, 59.46)),
    (28.976, 13.28, None),
    (-32.245, 1.6, (1.497, 81.54)),  # 5
    (90.88, 0.43, None),
    (99.186, 7.93, (1.95375, 32.32)),
    (-39.092, 0.93, None),
    (-33.367, 1.6, (1.76182, 26.52)),
    (-106.855, 0.15, None),  # 10
    (70.236, 4.92, (1.9165, 31.6)),
    (-143.887, 7.67, None),
    (54.18, 6.43, (1.497, 81.54)),
    (-89.718, 0.15, None),
    (71.998, 6.78, (1.59522, 67.74)),  # 15
    (-42.267, 1.2, (1.66565, 35.64)),
    (34.627, 4.68, None),
    (0.0, 4.73, None),  # 18: stop
    (-35.422, 6.39, (1.497, 81.54)),
    (-16.728, 1.3, (1.95375, 32.32)),  # 20
    (-58.275, 0.15, None),
    (10283.105, 7.19, (1.59522, 67.74)),
    (-26.692, 0.15, None),
    (-200.662, 6.97, (1.59522, 67.74)),
    (-28.805, 38.4, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 5.26433e-05, -1.9026e-07, 5.24224e-10, -8.03466e-13, 5.94465e-16),
    4: (0.0, 5.18369e-05, -1.736e-07, 2.61614e-10, 1.88637e-13, -8.6718e-16),
    21: (0.0, 1.49805e-05, 6.9134e-09, -1.43514e-11, -2.18168e-14, 6.27236e-18),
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
