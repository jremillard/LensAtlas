"""US12386161B2/example-4: telephoto lens, 16 elements, 198 mm, f/2.05. RayOptics 0.9.12.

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
EPD = 198 / 2.05
HALF_FIELD = 6.24

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (174.54, 5.0, (1.59349, 67)),  # 1
    (289.447, 0.2, None),
    (98.775, 13.84, (1.43387, 95.1)),
    (1295.204, 0.2, None),
    (84.449, 9.87, (1.497, 81.5)),  # 5
    (232.436, 0.2, None),
    (73.986, 17.37, (1.497, 81.5)),
    (-295.998, 2.0, (1.8707, 40.7)),
    (69.37, 4.61, None),
    (70.644, 6.3, (1.497, 81.5)),  # 10
    (177.413, 4.82, None),
    (478.926, 4.01, (1.94594, 18)),
    (-478.755, 0.2, None),
    (148.546, 3.0, (1.804, 46.5)),
    (46.627, 24.36, None),  # 15
    (0.0, 4.56, None),  # 16: stop
    (-79.969, 1.4, (1.7725, 49.6)),
    (800.0, 6.02, (1.51742, 52.4)),
    (-53.956, 14.09, None),
    (41.447, 4.25, (1.834, 37.2)),  # 20
    (225.784, 1.4, (1.84666, 23.8)),
    (51.524, 3.72, None),
    (-230.448, 4.98, (1.7645, 49.1)),
    (-69.264, 1.0, None),
    (-106.542, 1.49, (1.84666, 23.8)),  # 25
    (-80.086, 1.2, (1.497, 81.5)),
    (39.19, 7.26, None),
    (55.08, 3.12, (1.58313, 59.4)),
    (88.761, 38.05, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    23: (0.0, -9.23397e-06, -6.40417e-09, -9.52243e-12),
    24: (0.0, -7.11589e-06, -4.70098e-09, -6.63629e-12),
    29: (0.0, -6.7498e-07, -3.4542e-10, -7.82351e-13),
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
