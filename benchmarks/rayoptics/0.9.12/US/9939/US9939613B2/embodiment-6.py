"""US9939613B2/embodiment-6: wide-angle lens, 5 elements, 1.042 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.042 / 2.07
HALF_FIELD = 53.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.0062, 0.6, (1.83481, 42.7)),  # 1
    (3.007, 2.4028, None),
    (-27.0692, 0.7376, (1.7725, 49.6)),
    (1.8906, 0.7743, None),
    (141.8281, 2.8205, (1.90366, 31.3)),  # 5
    (-4.1616, 0.2077, None),
    (0.0, 0.7863, None),  # 7: stop
    (2.7006, 3.0519, (1.72903, 54)),
    (-1.3696, 0.5, (2.1478, 17.3)),
    (-2.9999, 1.3678, None),  # 10
    (0.0, 0.7, (1.5168, 64.1)),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-0.0959574, 3.40436e-03, 2.98797e-03, -6.90765e-04),
    9: (-1.00383, -2.77855e-02, 4.22185e-04, 6.41574e-03),
    10: (-11.4849, -2.72463e-02, 1.80108e-02, 1.82867e-04),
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
