"""US9291878B2/embodiment-4: camera lens, 14 elements, 41.65 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 41.65 / 1.25
HALF_FIELD = 14.6346

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (71.9042, 4.4261, (2.00069, 25.5)),  # 1
    (-674.8712, 0.4, None),
    (21.2272, 4.3005, (1.618, 63.4)),
    (25.9779, 3.285, None),
    (77.8791, 1.0, (1.76182, 26.6)),  # 5
    (19.5148, 6.9661, None),
    (0.0, 4.954, None),  # 7: stop
    (-21.7497, 1.0, (1.74077, 27.8)),
    (-2150.8365, 5.0609, (1.59282, 68.6)),
    (-32.1527, 0.2, None),  # 10
    (-49.4386, 1.0, (1.72825, 28.3)),
    (78.7359, 6.9505, (1.91082, 35.2)),
    (-38.2384, 0.2, None),
    (39.8255, 5.5022, (1.7725, 49.5)),
    (-307.8119, 1.8, None),  # 15
    (1522.9839, 0.8, (1.51823, 59)),
    (24.441, 7.1812, None),
    (22.0469, 2.4988, (1.497, 81.6)),
    (26.4049, 3.9137, None),
    (29.4591, 4.061, (1.58913, 61.3)),  # 20
    (-1173.8637, 0.8, None),
    (55.7141, 1.1937, (1.65412, 39.7)),
    (20.4717, 3.0252, None),
    (42.2233, 5.8869, (1.881, 40.1)),
    (-27.3759, 1.0, (1.72047, 34.7)),  # 25
    (165.7119, 14.8942, None),
    (0.0, 4.2, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    14: (0.0, -9.05394e-07, -5.35979e-09, 2.80118e-11, -1.50063e-14, -1.18866e-15, 1.02279e-17, -4.14772e-20, 8.42737e-23, -6.79062e-26),
    20: (0.0, -5.09864e-06, 1.17106e-07, -3.23255e-09, 4.57528e-11, -3.41477e-13, 9.69667e-16, 3.21495e-18, -2.94143e-20, 5.80037e-23),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
