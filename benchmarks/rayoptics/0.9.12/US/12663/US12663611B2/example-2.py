"""US12663611B2/example-2: camera lens, 18 elements, 102 mm, f/2.87. RayOptics 0.9.12.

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
EPD = 102 / 2.87
HALF_FIELD = 12.21

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (73.362, 5.3, (1.6968, 55.52)),  # 1
    (-109.7468, 8.2, None),
    (-46.1075, 1.0, (1.84666, 23.8)),
    (26.5543, 7.524, (1.92286, 20.88)),
    (-145.9538, 0.887, None),  # 5
    (-339.5091, 4.12, (1.59319, 67.9)),
    (-38.3498, 1.0, (1.71736, 29.57)),
    (49.2404, 6.944, (1.804, 46.6)),
    (-43.5214, 2.0, None),
    (0.0, 2.0, None),  # 10: stop
    (219.1588, 1.0, (1.834, 37.18)),
    (26.1206, 3.581, None),
    (-165.9036, 1.0, (1.6516, 58.62)),
    (62.1595, 0.2, None),
    (42.0615, 2.965, (1.94594, 17.98)),  # 15
    (156.1083, 29.363, None),
    (51.1323, 1.0, (1.94594, 17.98)),
    (29.4695, 7.0, (1.816, 46.59)),
    (-100.5432, 2.0, None),
    (202.927, 1.0, (1.59349, 67)),  # 20
    (67.0793, 2.32, None),
    (372.03, 1.0, (1.816, 46.59)),
    (22.8082, 4.271, (1.94594, 17.98)),
    (30.7973, 2.0, None),
    (32.4194, 2.177, (2.00069, 25.46)),  # 25
    (20.5772, 10.299, (1.834, 37.18)),
    (-230.0301, 2.427, None),
    (-48.5548, 1.0, (1.84666, 23.8)),
    (-1535.4051, 0.2, None),
    (80.9334, 2.419, (1.816, 46.59)),  # 30
    (147.0046, 33.259264, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -5.87404e-06, -2.70092e-09, 2.4029e-12, -5.67289e-15),
    17: (0.0, 2.80605e-07, 3.18648e-09, 2.4029e-12, 4.66027e-14),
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
