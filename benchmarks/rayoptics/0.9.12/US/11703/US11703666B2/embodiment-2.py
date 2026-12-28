"""US11703666B2/embodiment-2: wide-angle lens, 6 elements, 5.335 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 5.335 / 1.6
HALF_FIELD = 59.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.78, 1.0, (1.8411, 40.04)),  # 1
    (2.943, 2.333, None),
    (-21.774, 4.93, (1.8081, 22.76)),
    (-11.651, 0.608, None),
    (0.0, 2.848, None),  # 5: stop
    (22.292, 3.16, (1.592, 67.02)),
    (-7.88, 0.15, None),
    (33.098, 3.25, (1.603, 65.46)),
    (-8.0, 0.7, (1.7618, 26.61)),
    (26.023, 0.15, None),  # 10
    (19.336, 2.65, (1.618, 63.41)),
    (-26.047, 1.0, None),
    (0.0, 0.9, (1.5163, 64.15)),
    (0.0, 6.321, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.5057, -5.6702e-03, 3.103e-04, -1.0347e-05, 1.5386e-07),
    2: (-2.7781, 2.6087e-03, -1.6268e-04, 2.1555e-05, -7.3796e-07),
    6: (0.0, -9.8803e-05, -3.2297e-06, 1.9857e-07, 8.7236e-09),
    7: (0.0, 2.6671e-04, -6.0984e-06, 4.9488e-07, -1.3612e-08),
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
