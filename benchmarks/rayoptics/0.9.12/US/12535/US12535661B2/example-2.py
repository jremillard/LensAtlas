"""US12535661B2/example-2: camera lens, 7 elements, 12.399 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 12.399 / 1.3
HALF_FIELD = 32.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-12.6, 1.0, (1.65412, 39.7)),  # 1
    (41.811, 0.39, None),
    (13.558, 3.34, (1.85135, 40.1)),
    (-17.486, 2.58, None),
    (0.0, -0.16, None),  # 5: stop
    (16.386, 2.64, (1.7725, 49.6)),
    (-16.237, 0.46, (1.95906, 17.5)),
    (18.692, 1.2, None),
    (364.889, 0.49, (1.51742, 52.4)),
    (11.336, 3.91, (1.95375, 32.3)),  # 10
    (-33.666, 4.46, None),
    (-13.17, 1.2, (1.5311, 55.9)),
    (23.204, 0.79, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.11, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.35241e-04, -8.30587e-07, 1.456e-08, 0.0, 0.0),
    4: (0.0, 7.0483e-05, -1.17794e-06, 1.9058e-08, 0.0, 0.0),
    12: (0.0, -3.51146e-03, 1.08913e-04, -2.33209e-06, 2.61924e-08, -7.96411e-11),
    13: (0.0, -2.55539e-03, 6.82893e-05, -1.03255e-06, 8.08461e-09, -2.43705e-11),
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
