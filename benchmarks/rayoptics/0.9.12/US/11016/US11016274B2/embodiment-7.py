"""US11016274B2/embodiment-7: wide-angle lens, 14 elements, 18.81 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 18.81 / 1.83
HALF_FIELD = 48.99

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (376.34, 2.32, (1.51633, 64.1)),  # 1
    (24.486, 15.23, None),
    (68.969, 1.88, (1.9027, 31)),
    (27.204, 9.37, None),
    (-38.405, 1.55, (1.59522, 67.7)),  # 5
    (72.985, 7.6, (1.816, 46.6)),
    (-62.496, 0.5, None),
    (43.393, 5.53, (1.9027, 31)),
    (-381.271, 2.06, None),
    (438.306, 4.04, (1.883, 40.8)),  # 10
    (-46.62, 1.5, (1.51742, 52.4)),
    (19.625, 4.62, None),
    (-76.613, 1.48, (1.54072, 47.2)),
    (76.613, 1.07, None),
    (23.574, 8.42, (1.497, 81.5)),  # 15
    (-36.61, 1.11, None),
    (0.0, 2.5, None),  # 17: stop
    (-44.58, 6.34, (1.497, 81.5)),
    (-15.174, 1.28, (1.8919, 37.1)),
    (-99.612, 0.23, None),  # 20
    (41.974, 8.64, (1.497, 81.5)),
    (-25.222, 0.2, None),
    (2782.761, 3.9, (1.51633, 64.1)),
    (-33.807, 1.0, None),
    (-1032.087, 1.0, (1.51742, 52.4)),  # 25
    (79.651, 39.52, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 5.5414e-04, 2.38594e-06, -1.51957e-06, 2.18938e-08, 4.19701e-09, -2.20786e-10, 5.1545e-12, -9.68907e-14, 7.97491e-16, -1.18541e-18, 1.97071e-18, 3.19021e-20, -5.75481e-21, 1.07902e-22),
    2: (0.0, 7.88455e-04, -6.55286e-05, 9.06413e-06, -1.0449e-06, 6.1348e-08, -9.65226e-10, -8.23057e-11, 1.61035e-12, 4.03093e-13, -2.84591e-14, 9.97239e-16, -3.95741e-17, 1.30232e-18, -1.56662e-20),
    4: (-1.13672, 0.0, 2.13266e-05, 0.0, 8.10213e-08, 0.0, -5.74533e-10, 0.0, 4.586e-12, 0.0, -8.65942e-15, 0.0, 0.0, 0.0, 0.0),
    8: (-0.913025, 1.25816e-04, -5.51588e-05, 1.48419e-05, -2.2131e-06, 1.23284e-07, 1.13754e-08, -2.14095e-09, 7.63159e-11, 7.93337e-12, -1.03447e-12, 6.62436e-14, -3.59192e-15, 1.43735e-16, -2.58239e-18),
    23: (-69158500.0, 0.0, -2.77923e-05, 0.0, 4.33847e-08, 0.0, -1.65159e-09, 0.0, 2.15985e-11, 0.0, -1.64462e-13, 0.0, 6.49421e-16, 0.0, -1.04017e-18),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
