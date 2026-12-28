"""US8861085B2/example-3: camera lens, 9 elements, 28.27 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 28.27 / 2.86
HALF_FIELD = 37.43

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (83.802, 2.94, (1.51633, 64.1)),  # 1
    (245.595, 0.1, None),
    (42.041, 1.5, (1.6968, 55.5)),
    (20.238, 3.95, None),
    (46.879, 1.5, (1.51633, 64.1)),  # 5
    (15.577, 12.41, None),
    (28.853, 3.27, (1.804, 46.6)),
    (2185.202, 7.67, None),
    (-144.971, 2.3, (1.72916, 54.7)),
    (-30.589, 1.0, None),  # 10
    (0.0, 1.6, None),  # 11: stop
    (517.258, 1.74, (1.64, 60.1)),
    (83.976, 3.13, None),
    (-15.944, 1.63, (1.76182, 26.5)),
    (168.593, 0.25, None),  # 15
    (100.956, 4.39, (1.7725, 49.6)),
    (-23.537, 0.8, None),
    (-72.175, 2.84, (1.58313, 59.4)),
    (-23.348, 37.9, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, -2.48914e-05, -2.41786e-09, -2.6296e-10),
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
