"""US5880879A/table-1: diffractive infrared objective, 3 to 5 um. RayOptics 0.9.12.

The rays start on a plane 20 mm in front of the lens.
"""

import json
import math

import numpy as np
from opticalglass.opticalmedium import InterpolatedMedium
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.oprops.doe import DiffractiveElement, radial_phase_fct
from rayoptics.raytr import trace
from scipy.optimize import brentq

DESIGN_NM = 4000.0
HALF_FIELD = 11.13
START = 20.0
STOP = 3

GERMANIUM = InterpolatedMedium(
    "germanium", pairs=[(3000.0, 4.044681), (4000.0, 4.024721), (5000.0, 4.015778)]
)
SILICON = InterpolatedMedium(
    "silicon", pairs=[(3000.0, 3.432322), (4000.0, 3.425300), (5000.0, 3.422067)]
)
ASPHERE = [0.0, 4.84182e-07, 1.65762e-10, 5.06262e-13]  # starts with r^2
PATH_MM = [-3.3364e-04, 2.2959e-07, 9.4152e-10, -8.7409e-12, 1.4345e-14]  # starts with r^2

ROWS = [  # radius (0 is flat), thickness, material
    (46.694, 4.0, GERMANIUM),
    (1 / 0.02180425, 32.4129, None),
    (0.0, 9.7375, None),
    (130.850, 6.0, GERMANIUM),
    (0.0, 10.9476, None),
    (0.0, 3.0, SILICON),
    (0.0, 23.0, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=20.0)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(DESIGN_NM, 1.0), (3000.0, 1.0), (5000.0, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = START
for i, (radius, thickness, material) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *([material] if material else [])])
    if i == 2:
        sm.ifcs[i].profile = EvenPolynomial(r=radius, coefs=ASPHERE)
    if i == STOP:
        sm.set_stop()
    if i == 5:
        sm.ifcs[i].phase_element = DiffractiveElement(
            coefficients=PATH_MM, ref_wl=DESIGN_NM, order=1, phase_fct=radial_phase_fct
        )
opm.update_model()


def launch(x, y, angle=0.0, wavelength=DESIGN_NM):
    a = math.radians(angle)
    start, direction = np.array([x, y, 0.0]), np.array([0.0, math.sin(a), math.cos(a)])
    return trace.trace(sm, start, direction, wavelength)[0]


def at_image(ray, axis):
    """Coordinate and slope at the image plane."""
    direction = ray[-2][1]
    return float(ray[-1][0][axis]), float(direction[axis] / direction[2])


def near_axis(wavelength, y=1e-3):
    """Focal length and focus from the image plane, from a ray close to the axis."""
    height, slope = at_image(launch(0.0, y, 0.0, wavelength), 1)
    return -y / slope, -height / slope


def chief_start(angle):
    """Height at which the ray through the center of the stop starts."""
    return brentq(lambda y: launch(0.0, y, angle)[STOP][0][1], -25.0, 5.0, xtol=1e-13)


focal, focus4 = near_axis(DESIGN_NM)


def distortion(fraction):
    """``fraction`` is that of the paraxial image height."""
    tangent = fraction * math.tan(math.radians(HALF_FIELD))
    angle = math.degrees(math.atan(tangent))
    height, _ = at_image(launch(0.0, chief_start(angle), angle), 1)
    return 100 * (abs(height) / (focal * tangent) - 1)


def field_focus(axis, step=0.01):
    """Focus of two rays close to the chief ray at the edge of the field."""
    y = chief_start(HALF_FIELD)
    pairs = [
        at_image(launch(s if axis == 0 else 0.0, y + (s if axis == 1 else 0.0), HALF_FIELD), axis)
        for s in (step, -step)
    ]
    (x1, u1), (x2, u2) = pairs
    return -(x1 - x2) / (u1 - u2)


print(json.dumps({
    "ih": focal * math.tan(math.radians(HALF_FIELD)),
    "dist100": distortion(1.0),
    "dist75": distortion(0.75),
    "dist50": distortion(0.5),
    "fc_x": field_focus(0),
    "fc_y": field_focus(1),
    "focus3": near_axis(3000.0)[1],
    "focus4": focus4,
    "focus5": near_axis(5000.0)[1],
}))
