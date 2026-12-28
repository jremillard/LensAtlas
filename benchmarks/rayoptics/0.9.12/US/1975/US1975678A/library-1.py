"""US1975678A/library-1: fast Sonnar-type camera lens, f/1.5. RayOptics 0.9.12.

RayOptics gets the indices of the Zemax report, so there is one model for each wavelength.
"""

import json
import math

import numpy as np
from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from scipy.optimize import newton

WAVES = (486.1327, 587.5618, 656.2725)
MAIN = 1  # the d line
FNO = 1.5
ANGLES = (0.0, 14.0, 21.0)
STOP = 7
VDY = (0.0, 0.1798849, 0.3792669)  # vignetting factors of the Zemax file, one for each angle
VCY = (0.0, 0.1799039, 0.3793056)
START = 10.0  # the rays start on a plane this far in front of surface 1

# refractive index at each of the wavelengths
L1 = (1.6454151, 1.6375023, 1.634056)
L2 = (1.6826679, 1.6727028, 1.6684517)
L3 = (1.4724225, 1.4675014, 1.4653096)
L4 = (1.7047568, 1.6890043, 1.6825401)
L5 = (1.5564776, 1.5481023, 1.5445412)
L6 = (1.6667799, 1.6578025, 1.6539374)
L7 = (1.5548378, 1.5488017, 1.5461301)

# radius of surface 1 and distance to the image
PATENT = (65.0, 41.11807499)
ZEMAX = (60.61502424, 34.75113055)


def table(first_radius, last_space):
    return [  # radius (0 is flat), thickness, glass
        (first_radius, 10.5, L1),
        (416.77, 0.5, None),
        (37.26, 11.7, L2),
        (104.34, 7.6, L3),
        (-247.0, 1.9, L4),
        (22.14, 11.95, None),
        (0.0, 1.95, None),  # stop
        (1904.0, 3.4, L5),
        (59.85, 22.4, L6),
        (-22.06, 8.4, L7),
        (-89.06, last_space, None),
    ]


def build(version, wave=MAIN, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["image", "f/#"], value=FNO)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=ANGLES[-1], flds=list(ANGLES))
    osp["wvls"] = WvlSpec([(WAVES[wave], 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, glass) in enumerate(table(*version), start=1):
        medium = [ConstantIndex(glass[wave], f"n{glass[wave]}")] if glass else []
        sm.add_surface([radius, thickness, *medium])
        if i == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


first_order = build(ZEMAX)["analysis_results"]["parax_data"].fod


def shoot(sm, nm, angle, height):
    direction = np.array([0.0, math.sin(angle), math.cos(angle)])
    return trace.trace(sm, np.array([0.0, height, 0.0]), direction, nm)[0]


def aimed_ray(sm, nm, angle, target):
    """The ray that meets the stop at the height `target`, followed out from the center."""
    height = -(START + first_order.enp_dist) * math.tan(angle)
    for goal in np.linspace(0.0, target, 11):
        height = newton(lambda h: shoot(sm, nm, angle, h)[STOP][0][1] - goal, height, tol=1e-9)
    return shoot(sm, nm, angle, height)


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    main = build(ZEMAX, MAIN, START)["seq_model"]
    # The stop is filled up to the real edge ray of the axial beam.
    stop_radius = shoot(main, WAVES[MAIN], 0.0, first_order.enp_radius)[STOP][0][1]
    out = 0.0
    for wave, nm in enumerate(WAVES):
        sm = build(ZEMAX, wave, START)["seq_model"]
        for angle, shift, shrink in zip(ANGLES, VDY, VCY):
            for edge in (1.0, -1.0):
                target = (shift + edge * (1 - shrink)) * stop_radius
                ray = aimed_ray(sm, nm, math.radians(angle), target)
                out = max(out, math.hypot(*ray[-1][0][:2]))
    return out


patent = build(PATENT)["analysis_results"]["parax_data"].fod
out = {"f": float(patent.efl), "zemax_f": abs(float(first_order.efl))}
out["zemax_bf"] = float(first_order.bfl)
out["zemax_ih"] = largest()
print(json.dumps(out))
