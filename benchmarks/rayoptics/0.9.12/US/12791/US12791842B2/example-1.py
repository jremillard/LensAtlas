"""US12791842B2/example-1: camera lens, 9 elements, 28.819 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 28.819 / 2.87
HALF_FIELD = 37.317

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-60.48802, 0.7, (1.5927, 35.27)),  # 1
    (11.61464, 3.1, (1.85135, 40.13)),
    (561.56916, 1.0, None),
    (0.0, 3.85, None),  # 4: stop
    (35.5, 2.5, (2.001, 29.12)),  # 5
    (-14.64116, 0.7, (1.72825, 28.38)),
    (30.24772, 3.95, None),
    (-9.76003, 0.9, (1.84666, 23.8)),
    (-30.93498, 0.2, None),
    (0.0, 6.3, (1.7725, 49.62)),  # 10
    (-17.91507, 0.1, (1.56093, 36.64)),
    (-17.0, 4.3, None),
    (414.76419, 5.1, (1.80139, 45.46)),
    (-27.47335, 3.7, None),
    (-34.0, 1.1, (1.6727, 32.19)),  # 15
    (500.0, 10.04, None),
    (0.0, 1.6, (1.5168, 63.88)),
    (0.0, 0.859803, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.25556e-05, 1.12657e-07, 0.0, -5e-12, 0.0),
    12: (0.0, 2.167e-05, -5.98193e-08, 8.7925e-10, -1.62238e-12, 4.0802e-15),
    14: (0.0, 1.90302e-05, 5.11786e-08, -1.22839e-10, 1.54556e-13, -5.3811e-17),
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
