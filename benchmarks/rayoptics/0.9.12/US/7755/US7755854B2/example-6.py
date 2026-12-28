"""US7755854B2/example-6: miniature camera lens, 4 elements, 5.65 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.65 / 2.88
HALF_FIELD = 31.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1: stop
    (2.032, 1.17, (1.48749, 70.2)),
    (-19.387, 0.07, None),
    (7.124, 0.4, (1.607, 27)),
    (2.859, 0.89, None),  # 5
    (-4.305, 1.34, (1.5318, 56)),
    (-1.347, 0.2, None),
    (-11.786, 0.65, (1.5318, 56)),
    (1.608, 0.8, None),
    (0.0, 0.1, (1.51633, 64.1)),  # 10
    (0.0, 0.750527, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.67766, 4.6248e-03, 2.462e-03, -4.2156e-03, 0.0, 0.0),
    3: (-30.0, -2.2218e-02, -2.1619e-02, 4.8043e-03, 0.0, 0.0),
    4: (6.2524, -2.018e-02, -3.0889e-02, 1.4047e-02, 0.0, 0.0),
    5: (2.5869, -3.4472e-03, -1.3727e-02, 4.1297e-03, 2.5964e-03, 0.0),
    6: (7.2372, 6.2576e-03, -1.4484e-02, 7.5804e-03, -2.2132e-03, 0.0),
    7: (-4.135, -3.7854e-02, 9.9163e-03, -3.5426e-03, 1.4842e-03, -2.0334e-04),
    8: (17.963, -5.0098e-02, 8.7482e-03, 9.5236e-04, -3.0031e-04, 1.8034e-05),
    9: (-8.6658, -4.3034e-02, 9.5044e-03, -1.5622e-03, 1.3987e-04, -5.0714e-06),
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
