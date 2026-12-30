# US4033678A, example 1: rear-view system of two elliptical cylinder mirrors

- lens: US4033678A/example-1
- source: US4033678A
- example: Example 1 with Tables I to V, in text.md
- type: viewing system, mirrors
- elements: 2
- surfaces: sphere, toroid, mirror, decentered
- materials: mirrors only
- configurations: 1
- object: infinity
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: AI

## Description

A periscope for the driver of a truck: two concave mirrors, each a cylinder with an elliptical
cross-section, show the view to the rear. Light from behind meets the outer mirror beside the
vehicle, comes to a line focus halfway and is made parallel again by the inner mirror in front of
the driver. The two mirrors together show the view upright, not reversed and in natural size, over
30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along z. The axes do not turn around at a mirror.
  All surfaces have parallel axes here, so there are only shifts and no tilts.
- A coordinate break moves the axes for everything after it.
- z is the s axis of the patent, which is the long axis of the vehicle and points forward, and y
  is its t axis. The patent gives the curves as s = a sqrt(1 - t² / b²) with a = 2842.22 and b =
  1421.11. That is an ellipse with the radius b² / a = 710.555 at its end and K = b² / a² - 1 =
  -0.75.
- Toroid: a cylinder with its curve in the YZ plane. The curve is z = c y² / (1 + sqrt(1 - (1+K)
  c² y²)), with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: 4 mm diameter at the stop.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15), (0, 30).
- Image plane: none, the light leaves parallel.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -710.555, x: infinity | 0 | mirror | outer mirror, mirror 1c in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | toroid | y: -710.555, x: infinity | 0 | mirror | inner mirror, mirror 2c in the patent |
| 4 | coordinate break |  | -539.23 |  |  |
| 5 | sphere | infinity |  |  | stop, eye of the driver, image |

| surface | K | A4 |
|---|---|---|
| 1 | -0.75 | 0 |
| 3 | -0.75 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -313.1 | 0 | 0 | 0 | decenter first |
| 4 | 0 | 603 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| r0 | object angle | right eye, y = 32.5 mm at the pupil, image angle 0 deg | 0 | deg | 0.01 | printed | Table IV |
| l0 | object angle | left eye, y = -32.5 mm at the pupil, image angle 0 deg | -0.78 | deg | 0.01 | printed | Table IV |
| r1 | object angle | right eye, y = 32.5 mm at the pupil, image angle -5 deg | -4.85 | deg | 0.01 | printed | Table IV |
| l1 | object angle | left eye, y = -32.5 mm at the pupil, image angle -5 deg | -5.35 | deg | 0.01 | printed | Table IV |
| r2 | object angle | right eye, y = 32.5 mm at the pupil, image angle -10 deg | -9.9 | deg | 0.01 | printed | Table IV |
| l2 | object angle | left eye, y = -32.5 mm at the pupil, image angle -10 deg | -10.11 | deg | 0.01 | printed | Table IV |
| r3 | object angle | right eye, y = 32.5 mm at the pupil, image angle -15 deg | -15.02 | deg | 0.01 | printed | Table IV |
| l3 | object angle | left eye, y = -32.5 mm at the pupil, image angle -15 deg | -14.98 | deg | 0.01 | printed | Table IV |
| r4 | object angle | right eye, y = 32.5 mm at the pupil, image angle -20 deg | -20.06 | deg | 0.01 | printed | Table IV |
| l4 | object angle | left eye, y = -32.5 mm at the pupil, image angle -20 deg | -19.9 | deg | 0.01 | printed | Table IV |
| r5 | object angle | right eye, y = 32.5 mm at the pupil, image angle -25 deg | -24.99 | deg | 0.01 | printed | Table IV |
| l5 | object angle | left eye, y = -32.5 mm at the pupil, image angle -25 deg | -24.88 | deg | 0.01 | printed | Table IV |
| r6 | object angle | right eye, y = 32.5 mm at the pupil, image angle -30 deg | -30.05 | deg | 0.01 | printed | Table IV |
| l6 | object angle | left eye, y = -32.5 mm at the pupil, image angle -30 deg | -30.04 | deg | 0.01 | printed | Table IV |

## Printed but not compared

- Astigmatism in diopters and distortion in percent for several places of the eye (Tables I to V):
  see [text.md](../text.md).

## Notes

- There is no image. The light reaches the eye parallel. The last surface is the pupil of the eye.
- The angles are those of the patent: the image angle is the direction in which the eye looks, the
  object angle the one from which the light comes, both from the long axis of the vehicle and
  negative to the left. An object angle of -15 degrees is the field (0, 15) here.
- A trace from the eye through the two mirrors gives all object angles of Table IV within 0.01
  degrees, for both eyes. Two signs in the table (+24.88 and +27.43) are misprints for minus.
- The mirrors are used far from the ends of their ellipses: the middle ray meets both at 509 mm
  from the axis. A program has to take the crossing point on the side of positive y at surface 3
  and of negative y at surface 1.
- The size of the pupil is not printed; 4 mm is a usual size of the eye pupil.
- The other examples of the patent change the ellipses, but it does not print their sizes a and b.
- The numbers were read by an AI from the text of the patent and traced before they were taken.
