"""US6744570B1/library-c: four-element aspheric taking lens, f/4. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError
from scipy.optimize import brentq

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
FIELDS = (0.0, 20.0, 30.0)
F_NUMBER = 4.0
STOP = 3
START = 2.0  # object plane in front of the first vertex for the traced rays
IMAGE_HEIGHT = 4.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number), then K and A4 to A10
    (3.658, 1.456, (1.48749, 70.44), -0.285, 2.8518e-03, -1.7675e-04, 1.4775e-04, -1.8376e-05),
    (73.204, 0.709, (), -17, 6.3737e-03, -1.2019e-03, 1.1025e-04, -1.4631e-05),
    (0.0, 1.347, ()),  # stop
    (-3.303, 1.559, (1.53048, 55.72), 0.7392, -1.9887e-02, -1.8654e-02, 1.0823e-02, -9.8268e-04),
    (-1.519, 0.1, (), -0.74159, -4.1793e-04, -2.0223e-04, -3.3463e-04, 2.3695e-04),
    (-5.135, 1.559, (1.5834, 30.23), -1, -1.4443e-02, 3.9292e-03, -4.6118e-05, -7.7163e-05),
    (-8.75, 0.2, ()),
    (-7.043, 1.264, (1.53048, 55.72), 0, 3.9723e-04, 2.8397e-04, 1.8192e-06, -4.5178e-07),
    (3.768, 0.5, (), -6.5782, -1.1687e-02, 7.6776e-04, -4.9279e-05, 1.3179e-06),
    (0.0, 0.7, (1.5168, 64.2)),
    (0.0, 0.5571648584, ()),
]  # fmt: skip


def build(rows, object_distance, epd, stop=STOP):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=max(FIELDS), flds=list(FIELDS))
    osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
    sm.do_apertures = False
    sm.gaps[0].thi = object_distance
    for number, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *glass])
        if number == stop:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(first, last):
    """Surfaces first to last in air."""
    opm = build(ROWS[first - 1 : last], 1e10, 0.1, stop=1)
    return opm["analysis_results"]["parax_data"].fod.efl


focal = focal_length(1, len(ROWS))
epd = focal / F_NUMBER
parax = build(ROWS, 1e10, epd)["analysis_results"]["parax_data"]
fod = parax.fod
lens = build(ROWS, START, epd)["seq_model"]


def field(angle):
    """Direction and paraxial entrance pupil centre on the start plane, angle in radians."""
    direction = np.array([0.0, math.sin(angle), math.cos(angle)])
    return direction, -math.tan(angle) * (fod.enp_dist + START)


def chief_height(angle):
    """Real chief ray, aimed at the stop centre."""
    direction, y = field(angle)
    for _ in range(30):
        ray = trace.trace(lens, np.array([0.0, y, 0.0]), direction, WAVELENGTHS[1])[0]
        miss = ray[STOP][0][1]
        if abs(miss) < 1e-10:
            return abs(float(ray[-1][0][1]))
        moved = trace.trace(lens, np.array([0.0, y + 1e-7, 0.0]), direction, WAVELENGTHS[1])[0]
        y -= miss * 1e-7 / (moved[STOP][0][1] - miss)
    raise RuntimeError("chief ray not aimed")


# The rays fill the paraxial entrance pupil.
largest = 0.0
for angle in FIELDS:
    direction, centre = field(math.radians(angle))
    for wavelength in WAVELENGTHS:
        for py in (1.0, -1.0):  # top and bottom edge rays
            start = np.array([0.0, centre + py * epd / 2, 0.0])
            try:
                ray = trace.trace(lens, start, direction, wavelength)[0]
            except TraceError:  # total reflection or a missed surface: no light
                continue
            largest = max(largest, math.hypot(*ray[-1][0][:2]))

guess = math.atan(IMAGE_HEIGHT / focal)
angle = brentq(lambda a: chief_height(a) - IMAGE_HEIGHT, 0.9 * guess, 1.05 * guess)

scale = chief_height(1e-3) / math.tan(1e-3)  # height of a small angle, in the image plane
print(
    json.dumps(
        {
            "f": focal,
            "f_f1": focal / focal_length(1, 2),
            "f_fr": focal / focal_length(4, 9),  # rear lens unit: lenses 2 to 4
            "t4_f": ROWS[7][1] / focal,
            "f_f3": abs(focal / focal_length(6, 7)),
            "dist": 100 * (IMAGE_HEIGHT / (scale * math.tan(angle)) - 1),
            "zemax_f": abs(focal),
            "zemax_bf": fod.bfl,
            "zemax_ih": largest,
        }
    )
)
