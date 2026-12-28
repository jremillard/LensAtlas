"""US7821720B2/library-c: endoscope objective, f = 1.28, fields to 85 degrees. RayOptics 0.9.12."""

import json
import math

import numpy as np
from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D = 587.5618  # nm, for the values of the patent
ZEMAX = 550.0  # for the values of the Zemax file, which has other indices
FIELDS = (0.0, 25.0, 50.0, 75.0)  # the fields of the Zemax file
EPD = 0.45
STOP = 6
START = 1.0  # object plane in front of the first vertex for the traced rays
BACK = 6.0  # rays start this far in front of the paraxial entrance pupil

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number), index of the Zemax file at 0.55 um
    (10.0, 0.25, (), None),
    (9.8, 0.323, (1.743798, 44.86), 1.7450042),
    (0.99, 0.226, (), None),
    (1.95491, 0.3, (1.755201, 27.58), 1.7629203),
    (18.8461, 0.33, (), None),
    (0.0, 0.1, (), None),  # stop
    (-1.74834, 0.878, (1.743972, 44.85), 1.7446552),
    (-1.18107, 0.1, (), None),
    (2.60415, 1.283, (1.640639, 56.61), 1.6421442),
    (-1.33195, 0.4, (1.755201, 27.58), 1.7629203),
    (-3.56468, 0.2, (), None),
    (0.0, 1.5, (1.4585, 67.8), 1.4599516),
    (0.0, 0.11, (), None),
]


def build(rows, object_distance, stop, wavelength=D):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(wavelength, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = object_distance
    for number, (radius, thickness, glass, zemax) in enumerate(rows, start=1):
        if glass and wavelength == ZEMAX:
            glass = (ConstantIndex(zemax, f"n{number}"),)
        sm.add_surface([radius, thickness, *glass])
        if number == stop:
            sm.set_stop()
    opm.update_model()
    return opm


def group(first, last):
    """Focal length of surfaces first to last in air."""
    return build(ROWS[first - 1 : last], 1e10, 1)["analysis_results"]["parax_data"].fod.efl


parax = build(ROWS, 1e10, STOP, ZEMAX)["analysis_results"]["parax_data"]
fod = parax.fod
stop_radius = abs(parax.ax_ray[STOP][0])
lens = build(ROWS, START, STOP, ZEMAX)["seq_model"]


def aim(target, guess, angle):
    """Newton iteration for the ray through `target` on the stop.

    The ray is given by x and by its offset u, across its direction, from the line through the
    paraxial entrance pupil centre. This stays small at large field angles.
    """
    a = math.radians(angle)
    direction = np.array([0.0, math.sin(a), math.cos(a)])
    across = np.array([0.0, math.cos(a), -math.sin(a)])
    base = np.array([0.0, 0.0, START + fod.enp_dist]) - BACK * direction  # object coordinates

    def shoot(xu):
        start = base + np.array([xu[0], 0.0, 0.0]) + xu[1] * across
        return trace.trace(lens, start, direction, ZEMAX)[0]

    xu = guess.copy()
    for _ in range(40):
        ray = shoot(xu)
        miss = ray[STOP][0][:2] - target
        if np.abs(miss).max() < 1e-9 * stop_radius:
            return ray, xu
        columns = [
            (shoot(xu + step)[STOP][0][:2] - target - miss) / 1e-7 for step in 1e-7 * np.eye(2)
        ]
        xu = xu - np.linalg.solve(np.column_stack(columns), miss)
    raise RuntimeError("ray not aimed")


# The entrance pupil moves a lot with the field angle: follow the chief ray in small steps.
chiefs = {0: np.zeros(2)}
previous = np.zeros(2)
for angle in range(1, 76):
    _, xu = aim(np.zeros(2), 2 * chiefs[angle - 1] - previous, angle)
    previous, chiefs[angle] = chiefs[angle - 1], xu

largest = 0.0
for angle in FIELDS:
    for t in (math.pi / 2, -math.pi / 2):  # top and bottom edge rays
        xu = chiefs[int(angle)]
        slope = np.zeros(2)  # change of the ray per step of the pupil radius
        for i, r in enumerate(np.linspace(0.0, 1.0, 21)):
            p = np.array([r * math.cos(t), r * math.sin(t)])
            ray, new = aim(p * stop_radius, xu + slope, angle)
            if i:
                slope = new - xu
            xu = new
        largest = max(largest, math.hypot(*ray[-1][0][:2]))

print(
    json.dumps(
        {
            "f": group(1, len(ROWS)),
            "f_2_5": group(2, 5),
            "f_7_13": group(7, 13),
            "zemax_f": abs(fod.efl),
            "zemax_bf": fod.bfl,
            "zemax_ih": largest,
        }
    )
)
