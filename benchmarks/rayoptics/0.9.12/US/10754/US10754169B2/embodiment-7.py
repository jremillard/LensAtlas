"""US10754169B2/embodiment-7: telephoto lens, 16 elements, 82.9 mm, f/1.45. RayOptics 0.9.12.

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
EPD = 82.9 / 1.45
HALF_FIELD = 10.26

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (78.278, 8.01, (1.90366, 31.3)),  # 1
    (441.653, 1.34, None),
    (46.025, 6.32, (1.59522, 67.7)),
    (91.001, 1.93, None),
    (167.029, 1.8, (1.65412, 39.7)),  # 5
    (34.648, 5.17, None),
    (83.439, 8.8, (1.59522, 67.7)),
    (-63.374, 1.8, (1.65412, 39.7)),
    (68.327, 14.73, None),
    (73.217, 1.2, (1.7552, 27.5)),  # 10
    (26.079, 9.93, (1.8515, 40.8)),
    (1003.533, 2.5, None),
    (0.0, 1.5, None),  # 13: stop
    (221.064, 1.0, (1.74, 28.3)),
    (36.374, 5.92, None),  # 15
    (-62.993, 1.0, (1.65412, 39.7)),
    (39.204, 4.79, (1.92286, 20.9)),
    (233.209, 2.0, None),
    (51.629, 8.16, (1.497, 81.5)),
    (-46.493, 1.2, (1.74077, 27.8)),  # 20
    (35.301, 6.34, (1.91082, 35.3)),
    (165.22, 0.23, None),
    (103.224, 7.51, (2.001, 29.1)),
    (-55.857, 1.4, (1.5927, 35.3)),
    (44.648, 6.71, (1.8322, 40.1)),  # 25
    (-630.797, 37.97, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    26: (-310.292, 3.88746e-06, 2.10533e-09, -1.64144e-12, 4.30538e-15),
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
