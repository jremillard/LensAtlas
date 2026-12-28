"""US12724252B2/example-1: wide-angle lens, 8 elements, 18.4 mm, f/5.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 18.4 / 5.72
HALF_FIELD = 50.09

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-357.725, 1.2, (1.69343, 53.3)),  # 1
    (6.954, 2.756, None),
    (12.294, 2.3, (1.90043, 37.38)),
    (28.572, 8.153, None),
    (0.0, 1.0, None),  # 5
    (0.0, 0.7, None),  # 6: stop
    (7.133, 2.598, (1.497, 81.61)),
    (-41.896, 0.221, None),
    (12.222, 1.449, (1.5311, 55.91)),
    (12.544, 0.852, None),  # 10
    (-32.13, 2.22, (1.497, 81.61)),
    (-6.73, 0.9, (1.860999, 37.1)),
    (-21.076, 7.266, None),
    (-10.583, 1.2, (1.88202, 37.23)),
    (-14.489, 5.0, None),  # 15
    (111.344, 3.056, (1.95375, 32.33)),
    (-162.063, 8.587137, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0, 1.5424e-06, -8.3988e-08, -3.0649e-10, 4.4239e-12),
    2: (-0.364, -6.44e-05, -8.2111e-07, -7.4721e-09, -4.0071e-10),
    9: (0.0, -1.7502e-04, -4.9201e-07, 5.436e-07, -4.5297e-11),
    10: (0.0, -2.7091e-04, 3.989e-08, 4.1729e-07, 4.0626e-08),
    13: (0.0, 4.6801e-04, 1.0244e-05, 1.2203e-07, -1.5857e-10),
    14: (-0.014, 3.5436e-04, -2.4094e-06, 7.1549e-09, -6.6462e-11),
    15: (-0.146, 3.225e-04, -1.9429e-06, 7.6924e-10, 1.5871e-11),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
