"""US9223119B2/example-2: camera lens, 11 elements, 18.58 mm, f/3.26. RayOptics 0.9.12.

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
EPD = 18.58 / 3.26
HALF_FIELD = 36.32

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 2.5, None),  # 1
    (32.389, 1.6, (1.91082, 35.3)),
    (15.821, 7.22, None),
    (-8566.34, 1.2, (1.83481, 42.7)),
    (28.799, 1.0, None),  # 5
    (24.252, 3.9, (1.84666, 23.9)),
    (114.314, 33.55, None),
    (13.986, 1.56, (1.48749, 70.2)),
    (21.485, 4.0, None),
    (0.0, 1.0, None),  # 10: stop
    (34.559, 1.96, (1.58313, 59.4)),
    (-234.073, 1.0, None),
    (-62.991, 1.0, (1.84666, 23.9)),
    (20.007, 4.26, (1.72342, 38)),
    (-19.37, 5.3, None),  # 15
    (129.521, 1.59, (1.92286, 20.9)),
    (-37.438, 1.0, (1.72342, 38)),
    (17.445, 3.84, None),
    (19.603, 4.4, (1.6968, 55.5)),
    (-23.252, 1.0, (1.60342, 38)),  # 20
    (18.262, 20.94, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (1.05166, -1.15232e-04, -8.72019e-07, -2.524e-08, 1.76995e-10, 7.57582e-13),
    12: (-3516.07, -6.03318e-05, -2.89476e-07, -2.78464e-08, 2.32353e-10, 3.41924e-13),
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
