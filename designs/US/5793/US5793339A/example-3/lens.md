# Headset optics with a wide field, curved mirror, wedge lens and relay of six lenses

- lens: US5793339A/example-3
- source: US5793339A
- example: Example 3, in text.md
- type: eyepiece
- elements: 8
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- wavelength_um: 0.58756
- reading: AI

## Description

Optics for a display worn on the head, by Olympus, from the patent "Visual display apparatus". A
tilted curved mirror in front of the eye makes a picture in the air. A wedge-shaped lens with two
tilted aspheric surfaces and a relay of six lenses throw it onto a small display beside the eye.
The field of one eye is 85 degrees wide.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives Y and Z of each surface from the middle of the pupil and an angle in the plane
  of the drawing, positive from +z towards +y. The relay lenses share one axis, along which their
  distances are measured. The display is shifted and tilted against that axis. The shifts, tilts
  and distances here were calculated from these numbers.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 10.
- Fields, field angle in deg as (x, y): (0, 0), (0, -30), (0, -60), (0, 25), (33.75, 0), (33.75,
  -30), (33.75, -60), (33.75, 25).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 53.111 | air | stop, pupil of the eye, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -74.09, x: -57.656 | -47.095 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -18.246, x: -43.172 | -18.6500207 | 1.57802 / 62.7 | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -24.911, x: -31.173 | -14.1307484 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -39.173 | -9.02 | 1.75 / 25 | surface 5 in the patent |
| 10 | sphere | -17.289 | -11.27 | 1.7 / 35 | surface 6 in the patent |
| 11 | sphere | 39.426 | -3.284 | air | surface 7 in the patent |
| 12 | sphere | -40.17 | -8.804 | 1.62 / 60.3 | surface 8 in the patent |
| 13 | sphere | 16.227 | -1 | 1.755 / 27.6 | surface 9 in the patent |
| 14 | sphere | 80.847 | -4.432 | air | surface 10 in the patent |
| 15 | sphere | -48.678 | -8.248 | 1.62 / 60.3 | surface 11 in the patent |
| 16 | sphere | 65.536 | -0.221 | air | surface 12 in the patent |
| 17 | sphere | -25.065 | -9.852 | 1.71554 / 47.1 | surface 13 in the patent |
| 18 | sphere | -70.239 | -4.792 | air | surface 14 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0.052441 | -0.019788 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 1.56147 | -1.14201 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 2.91234 | -0.127403 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -31.367 | 0 | 0 | 0 | decenter first |
| 4 | 0 | 4.291 | -54.715 | 0 | 0 | decenter first |
| 6 | 0 | -12.1514235 | 8.715 | 0 | 0 | decenter first |
| 8 | 0 | 1.5861174 | 12.313 | 0 | 0 | decenter first |
| 19 | 0 | -1.482 | -15.041 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the pupil, straight ahead, meets the display, distance from its middle | (0, 0) | 0 | mm | 0.05 | printed | place of the display in the table |

## Printed but not compared

- Values of the conditions (1) to (3). They follow from the radii and tilts.
- Spot diagrams: only as figures.

## Notes

- Direction of the light: the table runs from the eye to the display, against the real direction.
- Field: the patent prints 25 degrees towards the nose and 60 degrees towards the temple for one
  eye, and 33.75 degrees up and down. y is the horizontal direction here, x the vertical one. Both
  eyes together see 120 degrees.
- Check: rays were traced from the eye to the display for all fields. With a pupil of 4 mm they
  meet within 0.02 to 0.05 mm (rms diameter), with the full 10 mm within 0.06 to 0.18 mm.
- Misprint: the patent prints 33.687 degrees for the tilt of the second surface of the wedge lens
  (surface 4), and the same number again for the relay lens in the next row. With it the picture
  is blurred, and the ray straight ahead misses the middle of the display by 1.4 mm. A tilt of
  46.0 degrees was found by tracing: then the ray meets the middle within 0.01 mm and all fields
  are sharp. So 46.0 is used here. It is no printed number.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
