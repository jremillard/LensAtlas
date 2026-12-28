"""US11300763B2/example-7: telephoto lens, 20 elements, 789.82 mm, f/5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 789.82 / 5.88
HALF_FIELD = 1.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (225.654, 11.32, (1.59349, 67)),  # 1
    (2469.202, 184.69, None),
    (98.977, 12.83, (1.43387, 95.1)),
    (-192.506, 0.2, None),
    (-220.566, 1.8, (1.85478, 24.8)),  # 5
    (164.47, 1.0, None),
    (83.667, 7.41, (1.43387, 95.1)),
    (565.944, 18.66, None),
    (90.641, 5.2, (1.89286, 20.4)),
    (2008.811, 0.41, None),  # 10
    (-10922.623, 1.2, (1.8042, 46.5)),
    (46.022, 8.57, (1.43875, 94.7)),
    (676.931, 2.0, None),
    (646.937, 1.62, (1.8042, 46.5)),
    (98.935, 50.26, None),  # 15
    (0.0, 22.0, None),  # 16: stop
    (207.606, 2.09, (1.43875, 94.7)),
    (-167.383, 1.0, None),
    (103.573, 2.85, (2.00069, 25.5)),
    (-153.956, 1.76, (1.72916, 54.7)),  # 20
    (42.557, 2.86, None),
    (-79.511, 1.62, (1.72916, 54.7)),
    (92.583, 2.5, None),
    (59.043, 2.74, (1.62588, 35.7)),
    (-388.216, 2.0, None),  # 25
    (138.802, 4.36, (1.66565, 35.6)),
    (-35.745, 1.2, (1.59522, 67.7)),
    (52.963, 0.2, None),
    (49.235, 5.06, (1.66565, 35.6)),
    (-45.137, 1.2, (1.94595, 18)),  # 30
    (554.146, 2.0, None),
    (0.0, 2.0, (1.51633, 64.1)),
    (0.0, 30.69, None),
    (147.955, 5.79, (1.51742, 52.4)),
    (-35.983, 1.2, (1.59522, 67.7)),  # 35
    (-227.566, 1.85, None),
    (-50.132, 2.0, (1.497, 81.5)),
    (-99.04, 82.9, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -6.52695e-10, -2.94089e-14, 6.84453e-19, -4.68155e-22),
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
