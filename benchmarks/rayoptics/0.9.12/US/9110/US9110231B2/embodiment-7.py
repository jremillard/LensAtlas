"""US9110231B2/embodiment-7: camera lens, 9 elements, 1 mm, f/2.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1 / 2.09
HALF_FIELD = 42.8216

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.26, 0.0601, (1.88202, 37.2)),  # 1
    (0.5911, 0.3949, None),
    (-44.4379, 0.0515, (1.48749, 70.4)),
    (1.4183, 0.2205, None),
    (1.3804, 0.1392, (2.001, 29.1)),  # 5
    (-4.5139, 0.0682, None),
    (-1.5268, 0.0515, (1.80518, 25.5)),
    (-8.1945, 0.1462, (1.60311, 60.7)),
    (-1.084, 0.1887, None),
    (0.0, 0.3046, None),  # 10: stop
    (-1.305, 0.0473, (1.82115, 24.1)),
    (9.8648, 0.0829, None),
    (-2.2619, 0.1378, (1.6968, 55.5)),
    (-0.8206, 0.0043, None),
    (-6.5333, 0.2913, (1.6968, 55.5)),  # 15
    (-0.7599, 0.0787, None),
    (-5.8548, 0.0515, (2.00069, 25.5)),
    (5.1312, 1.417401, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -6.96803e-02, 1.06733e-01, -2.79321e+00, 1.09438e+01, -2.32036e+01),
    11: (0.0, -1.19748e+00, 6.56409e-01, -3.20657e+01, 1.69965e+02, -5.87842e+02),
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
