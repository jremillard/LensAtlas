"""US6744570B1/library-b: four-element aspheric taking lens, f/4. RayOptics 0.9.12."""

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

L1 = (1.48749, 70.44)
L2 = L4 = (1.53048, 55.72)
L3 = (1.5834, 30.23)
FILTER = (1.5168, 64.2)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A10
    (3.085, 1.254, L1, -0.46097, 1.6932e-03, -1.1741e-04, 5.7949e-05, -7.1896e-05),
    (132.361, 0.519, (), -15.0, 2.7344e-03, -2.6419e-03, -7.5325e-05, 7.308e-05),
    (0.0, 1.333, ()),
    (-2.84, 1.37, L2, 1.0, -3.1677e-02, -7.5942e-03, 9.1685e-03, 4.1558e-04),
    (-1.406, 0.215, (), -0.75448, -5.2179e-03, 2.5889e-03, -6.8847e-05, 4.7898e-04),
    (-2.977, 1.421, L3, -0.9599, -1.8898e-02, 5.4964e-03, 3.2997e-04, -2.6481e-04),
    (-4.231, 0.2, ()),
    (-3.893, 0.929, L4, 0.0, 4.8378e-04, 6.0634e-04, 1.9793e-05, -1.6558e-06),
    (4.977, 0.5, (), -7.0, -1.6306e-02, 9.814e-04, -4.1108e-05, 6.5479e-07),
    (0.0, 0.7, FILTER),
    (0.0, 0.5396698903, ()),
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
