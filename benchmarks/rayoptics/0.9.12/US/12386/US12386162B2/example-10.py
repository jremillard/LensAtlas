"""US12386162B2/example-10: camera lens, 13 elements, 51.61 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 51.61 / 1.85
HALF_FIELD = 23.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-47.4842, 2.0, (1.6727, 32.2)),  # 1
    (49.342, 2.9, (1.94595, 18)),
    (105.06869, 2.85, None),
    (-214.61709, 6.65, (1.72916, 54.6)),
    (-47.45376, 0.64, None),  # 5
    (36.92032, 0.1, (1.56093, 36.6)),
    (37.08029, 5.65, (1.804, 46.6)),
    (227.67817, 0.25, None),
    (28.81243, 7.4, (1.59319, 67.9)),
    (-141.32, 1.5, (1.64769, 33.7)),  # 10
    (21.19231, 5.13, None),
    (0.0, 10.32, None),  # 12: stop
    (0.0, 2.7, None),
    (-23.47056, 1.1, (1.64769, 33.7)),
    (682.91466, 0.2, None),  # 15
    (83.29512, 5.0, (1.77377, 47.2)),
    (-35.02672, 2.57, None),
    (-71.96528, 6.4, (1.49782, 82.6)),
    (-23.20263, 6.4, None),
    (-192.79576, 2.95, (1.94595, 18)),  # 20
    (-65.623, 2.0, (1.64769, 33.7)),
    (-664.5373, 2.909, None),
    (-51.20031, 1.9, (1.64769, 33.7)),
    (0.0, 10.5, None),
    (0.0, 1.6, (1.5168, 64.1)),  # 25
    (0.0, 1.011, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.82693e-07, -2.32147e-10, 1.82978e-12, -1.19713e-15),
    16: (0.0, -2.77465e-07, 1.84476e-08, -7.60811e-11, -2.05509e-13),
    17: (0.0, 1.46947e-05, 2.13572e-08, 8.25934e-11, -6.58549e-13),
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
# From surface 24.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[23:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
