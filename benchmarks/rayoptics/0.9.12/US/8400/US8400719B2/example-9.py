"""US8400719B2/example-9: camera lens, 9 elements, 14.42 mm, f/1.76. RayOptics 0.9.12.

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
EPD = 14.42 / 1.76
HALF_FIELD = 37.6445

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.7431, 1.8671, (1.84666, 23.8)),  # 1
    (38.0901, 0.2, None),
    (21.2265, 1.0, (1.51788, 70.1)),
    (9.1833, 7.6285, None),
    (0.0, 4.07, None),  # 5: stop
    (-7.7957, 0.7, (1.72969, 27.8)),
    (194.3738, 0.01, (1.56732, 42.8)),
    (194.3738, 2.7418, (1.883, 40.8)),
    (-11.5752, 0.2, None),
    (20.3886, 4.5501, (1.883, 40.8)),  # 10
    (-14.8361, 0.01, (1.56732, 42.8)),
    (-14.8361, 0.7, (1.68612, 30.1)),
    (18.7385, 1.2426, None),
    (28.1224, 2.8551, (1.68863, 52.9)),
    (-29.0261, 16.219651, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 1.32817e-05, 1.06455e-07, 2.5189e-09),
    15: (-1.0, 9.17495e-05, 3.98302e-09, 4.41564e-09),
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
