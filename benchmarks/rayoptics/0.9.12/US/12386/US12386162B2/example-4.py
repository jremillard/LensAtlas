"""US12386162B2/example-4: camera lens, 14 elements, 51.6 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 51.6 / 1.85
HALF_FIELD = 23.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-49.34582, 1.8, (1.64769, 33.7)),  # 1
    (46.34338, 4.852, (1.94595, 18)),
    (88.17135, 2.83, None),
    (-385.68443, 6.805, (1.755, 52.3)),
    (-55.81519, 0.1, None),  # 5
    (32.37146, 0.3, (1.56093, 36.6)),
    (34.7866, 6.291, (1.755, 52.3)),
    (3421.8081, 0.2, None),
    (34.21341, 7.021, (1.59319, 67.9)),
    (-76.80721, 1.5, (1.64769, 33.7)),  # 10
    (20.90542, 5.045, None),
    (0.0, 10.336, None),  # 12: stop
    (0.0, 2.7, None),
    (-23.99823, 1.1, (1.64769, 33.7)),
    (814.45031, 0.2, None),  # 15
    (93.44777, 5.1, (1.804, 46.6)),
    (-40.16052, 0.152, (1.56093, 36.6)),
    (-34.60672, 3.204, None),
    (-128.30142, 6.4, (1.49782, 82.6)),
    (-26.31276, 2.5, None),  # 20
    (-78.26552, 2.798, (1.94595, 18)),
    (-44.00653, 2.232, None),
    (-46.73961, 2.0, (1.64769, 33.7)),
    (-150.55235, 2.958, None),
    (-40.0, 1.9, (1.64769, 33.7)),  # 25
    (-179.87126, 10.5, None),
    (0.0, 1.6, (1.5168, 64.1)),
    (0.0, 0.999, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.82369e-06, -1.73726e-09, 2.00735e-12, -4.327e-15),
    18: (0.0, 1.61711e-05, 1.10899e-08, 3.81964e-11, -1.19949e-13),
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
# From surface 26, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
