"""US10866390B2/embodiment-5: camera lens, 12 elements, 95 mm, f/1.26. RayOptics 0.9.12.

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
EPD = 95 / 1.26
HALF_FIELD = 12.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (89.548, 8.89, (1.6968, 55.5)),  # 1
    (150.0, 0.3, None),
    (56.578, 14.91, (1.497, 81.5)),
    (243.034, 0.3, None),
    (49.543, 13.26, (1.497, 81.5)),  # 5
    (153.368, 0.5, None),
    (113.69, 10.0, (1.72047, 34.7)),
    (28.623, 11.65, None),
    (0.0, 9.33, None),  # 9: stop
    (-66.946, 3.0, (1.66565, 35.6)),  # 10
    (82.011, 10.14, (1.83481, 42.7)),
    (-67.09, 1.88, None),
    (-36.739, 2.0, (1.5927, 35.3)),
    (91.601, 7.47, (1.90043, 37.4)),
    (-60.606, 1.5, None),  # 15
    (129.962, 10.12, (1.804, 46.5)),
    (-34.529, 2.5, (1.6727, 32.1)),
    (249.829, 5.85, None),
    (-40.287, 4.0, (1.48749, 70.2)),
    (591.791, 7.21, (1.90043, 37.4)),  # 20
    (-78.638, 13.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -6.69904e-07, 1.0385e-10, 1.67742e-14),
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
