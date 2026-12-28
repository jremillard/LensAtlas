"""US10082648B2/table-33: wide-angle lens, 6 elements, 6.28 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 6.28 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.725, 3.7, (1.58313, 59.5)),  # 1
    (2.401, 3.17, None),
    (-8.306, 2.96, (1.8208, 42.7)),
    (-7.524, -0.51, None),
    (0.0, 4.51, None),  # 5: stop
    (24.34, 3.05, (1.55032, 75.5)),
    (-10.063, 0.1, None),
    (11.469, 3.45, (1.58913, 61.3)),
    (-11.469, 1.0, (1.84666, 23.8)),
    (27.671, 1.42, None),  # 10
    (7.931, 2.77, (1.55332, 71.7)),
    (765.0, 3.935, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, -5.878e-04, -2.1924e-05, -1.0133e-06, 7.9301e-08, -1.6694e-09, 1.2239e-11),
    2: (-1.0, -1.8427e-05, -4.0068e-04, 6.3742e-05, -9.1011e-06, 8.3007e-07, -2.9446e-08),
    3: (-1.0, -1.306e-03, -9.4053e-05, 7.1625e-06, -4.5859e-07, -6.1625e-09, 0.0),
    4: (-1.0, -6.8363e-04, -6.9043e-06, -1.684e-06, 2.6085e-07, -1.3126e-08, 0.0),
    11: (0.0, -6.406e-05, 6.2909e-06, -8.9757e-08, -1.0643e-09, 0.0, 0.0),
    12: (0.0, -4.5495e-05, 2.6809e-05, -8.4677e-07, 6.2478e-09, 0.0, 0.0),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
