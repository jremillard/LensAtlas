"""US10082648B2/table-45: wide-angle lens, 6 elements, 6.61 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.61 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.5, 3.537, (1.58313, 59.5)),  # 1
    (2.572, 2.917, None),
    (-7.351, 2.821, (1.55332, 71.7)),
    (-6.5, -0.419, None),
    (0.0, 3.199, None),  # 5: stop
    (20.209, 3.397, (1.59282, 68.6)),
    (-9.695, 0.1, None),
    (10.378, 3.815, (1.59282, 68.6)),
    (-10.378, 1.0, (1.92286, 20.9)),
    (587.159, 0.349, None),  # 10
    (16.685, 2.2, (1.55332, 71.7)),
    (224.469, 3.639, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A14
    1: (-1.0, -1.93345e-04, -6.60222e-04, 0.0, -3.25902e-05, 0.0, -1.3879e-06, 0.0, 1.30847e-07, 0.0, -3.0064e-09, 0.0, 2.31405e-11),
    2: (-1.0, 0.0, -2.24645e-03, 0.0, 9.65534e-05, 0.0, -8.11262e-05, 0.0, 1.33573e-05, 0.0, -8.61099e-07, 0.0, 2.38868e-08),
    3: (-1.0, 0.0, -2.2062e-03, 0.0, -6.27326e-06, 0.0, 4.17157e-07, 0.0, 5.80187e-07, 0.0, -4.65725e-08, 0.0, 0.0),
    4: (-1.0, 0.0, -9.71837e-04, 0.0, 1.18419e-04, 0.0, -3.10838e-05, 0.0, 4.44148e-06, 0.0, -2.3708e-07, 0.0, 0.0),
    11: (0.0, 0.0, -5.74002e-04, 0.0, 6.78388e-05, 0.0, -2.25051e-06, 0.0, -1.01473e-08, 0.0, 1.55364e-09, 0.0, 0.0),
    12: (0.0, 0.0, -1.60217e-03, 0.0, 1.30989e-04, 0.0, -1.6697e-06, 0.0, -1.74956e-07, 0.0, 6.00202e-09, 0.0, 0.0),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
