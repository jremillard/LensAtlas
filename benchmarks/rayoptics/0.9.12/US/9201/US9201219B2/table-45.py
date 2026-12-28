"""US9201219B2/table-45: camera lens, 10 elements, 88.55 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 88.55 / 2.88
HALF_FIELD = 21.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1351.161, 2.5, (1.63854, 55.5)),  # 1
    (47.061, 21.2, None),
    (65.007, 6.65, (1.8042, 46.5)),
    (334.047, 4.21, None),
    (65.288, 6.01, (1.59282, 68.6)),  # 5
    (-259.126, 12.78, None),
    (-319.084, 2.0, (1.618, 63.4)),
    (99.906, 5.69, None),
    (0.0, 5.85, None),  # 9: stop
    (-49.185, 1.4, (1.8061, 33.3)),  # 10
    (60.987, 7.99, (1.497, 81.6)),
    (-40.93, 0.25, None),
    (61.777, 5.18, (1.80139, 45.5)),
    (-191.077, 5.68, None),
    (-114.378, 1.5, (1.54814, 45.8)),  # 15
    (63.756, 5.08, None),
    (911.791, 5.51, (1.8042, 46.5)),
    (-49.104, 4.22, None),
    (-45.079, 1.45, (1.48749, 70.4)),
    (-267.36, 71.706311, None),  # 20
]

ASPHERES = {  # surface: K, A4
    14: (0.0, 1.013e-06),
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
