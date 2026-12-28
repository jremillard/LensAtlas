"""US11092780B2/data-3: camera lens, 13 elements, 76 mm, f/1.3. RayOptics 0.9.12.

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
EPD = 76 / 1.3
HALF_FIELD = 15.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (60.522, 15.85, (1.497, 81.5)),  # 1
    (-211.61, 2.8, (1.65844, 50.9)),
    (112.574, 22.21, None),
    (51.612, 5.35, (1.90366, 31.3)),
    (98.396, 0.4, None),  # 5
    (35.386, 8.91, (1.497, 81.5)),
    (141.429, 4.54, None),
    (64.164, 2.0, (1.85478, 24.8)),
    (25.87, 9.23, None),
    (0.0, 3.95, None),  # 10: stop
    (-111.538, 1.49, (1.69895, 30.1)),
    (51.738, 6.09, (1.83481, 42.7)),
    (-111.907, 1.71, None),
    (-53.172, 1.58, (1.64769, 33.8)),
    (41.866, 1.0, (1.53876, 44.7)),  # 15
    (54.882, 7.41, (1.95375, 32.3)),
    (-63.186, 1.5, None),
    (105.246, 8.89, (1.90043, 37.4)),
    (-37.15, 1.67, (1.68893, 31.1)),
    (99.997, 5.11, None),  # 20
    (-46.693, 1.8, (1.59522, 67.7)),
    (-194.997, 11.5, None),
    (0.0, 2.3, (1.51633, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -3.10311e-06, -6.79487e-10, 8.52139e-13),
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[21:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
